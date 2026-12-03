#!/usr/bin/env python3
"""Gather your own past messages that could contain design feedback. Reads local files only; sends nothing.

  collect.py                                  Claude Code and Codex history on this machine
  collect.py --chatgpt conversations.json     plus a ChatGPT data export
  collect.py --text notes.md                  plus any text file (blank lines separate notes)
  collect.py --jsonl messages.jsonl           plus lines of {"date": "...", "text": "..."}
  collect.py --since 2026-01-01               only newer messages
  collect.py --all                            skip the design word filter and read everything
  collect.py --count                          print the numbers and write nothing

Writes batches to work/run-<time>/batches/. Messages already merged by add.py are skipped.
"""
import argparse, collections, datetime, io, json, pathlib, re, shutil, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import WORK, could_be_design, digest, load_state, load_jsonl, norm

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--home', default=str(pathlib.Path.home()), help='home folder that holds .claude and .codex')
ap.add_argument('--since', default='')
ap.add_argument('--chatgpt', action='append', default=[])
ap.add_argument('--text', action='append', default=[])
ap.add_argument('--jsonl', action='append', default=[])
ap.add_argument('--no-claude', action='store_true')
ap.add_argument('--no-codex', action='store_true')
ap.add_argument('--batch', type=int, default=20)
ap.add_argument('--count', action='store_true')
ap.add_argument('--all', action='store_true', help='keep every message, not only ones with design words')
a = ap.parse_args()
HOME = pathlib.Path(a.home).expanduser()
notes = []

INJECTED = ('<command', '<local-command', '<task-notification', '<system', '<teammate-message', 'Caveat:', '[Request interrupted',
            'This session is being continued', '# AGENTS.md', '<environment', '<INSTRUCTIONS', '<user_instructions', '<turn_aborted',
            '<subagent', '<codex', '<skill', '<automation', 'Automation:', '<recommended_plugins')

def clean(t):
    """Strip what a tool added or the person pasted, keeping the words they wrote."""
    t = re.sub(r'<pasted_content\b.*?</pasted_content[^>]*>', ' [pasted text] ', t, flags=re.S)
    if 'My request for Codex:' in t:
        t = t.split('My request for Codex:', 1)[1]
    t = re.sub(r'<(in-app-browser-context|recommended_plugins|goal_context|environment_context|system-reminder|heartbeat|codex_internal_context|runtime_info)\b.*?</\1>', ' ', t, flags=re.S)
    t = re.sub(r'<image\b[^>]*>|</image>', ' [image] ', t)
    t = re.sub(r'```.*?```', ' [code block] ', t, flags=re.S)
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' [image] ', t)
    return re.sub(r'[ \t]+', ' ', t).strip()

FIRST_PERSON = re.compile(r"\b(I|I'm|I've|I'd|I'll|my|me|we|we're|our|let's|you're|just|like|okay|yeah|please|can you|could you|don't)\b", re.I)

def agent_written(t):
    """Long structured briefs that never sound like a person talking were probably written by an agent. Their wording is not yours."""
    w = len(t.split())
    s = 0
    s += 2 * (len(re.findall(r'^#{1,4} ', t, re.M)) >= 2) + (len(re.findall(r'^\s*(?:[-*]|\d+[.)])\s+', t, re.M)) >= 6)
    s += bool(re.match(r'\s*(You are|Goal:|Task:|Objective|Role:|Read-only|Audit |Work in|Repo|Workspace|Context:)', t))
    s += 2 * (w > 80 and len(FIRST_PERSON.findall(t)) / max(1, w) < .012) + (w > 250 and not re.search(r"\b(I|I'm|I've|I'd)\b", t)) + (len(re.findall(r'`[^`]+`', t)) >= 4)
    return s >= 3

def text_of(content):
    if isinstance(content, str):
        return content
    return ' '.join(c.get('text', '') for c in content or [] if isinstance(c, dict) and c.get('type') in ('text', 'input_text', 'output_text'))

def claude_code():
    files = list((HOME / '.claude' / 'projects').glob('*/*.jsonl'))
    for f in files:
        before = ''
        try:
            lines = f.open(encoding='utf-8', errors='ignore')
        except OSError:
            continue
        with lines:
            for line in lines:
                if len(line) > 400000 or ('"user"' not in line and '"assistant"' not in line):
                    continue
                try:
                    o = json.loads(line)
                except ValueError:
                    continue
                m = o.get('message')
                if not isinstance(m, dict) or o.get('isSidechain') or o.get('isMeta'):
                    continue
                content = m.get('content')
                if isinstance(content, list) and any(isinstance(c, dict) and c.get('type') == 'tool_result' for c in content):
                    continue
                t = text_of(content).strip()
                if not t:
                    continue
                if o.get('type') == 'assistant':
                    before = t
                    continue
                # sdk-cli and sdk-py are scripts talking to Claude, not you
                if o.get('entrypoint') in ('sdk-cli', 'sdk-py') or t.startswith(INJECTED):
                    continue
                yield dict(source='claude', date=o.get('timestamp'), label=pathlib.Path(o.get('cwd') or '').name, context=before[-450:], text=t)

def open_rollout(f):
    if f.suffix != '.zst':
        return f.open(encoding='utf-8', errors='ignore'), None
    z = shutil.which('zstd') or shutil.which('zstd', path='/opt/homebrew/bin:/usr/local/bin')
    if not z:
        if 'Compressed Codex sessions were skipped: install zstd to include them.' not in notes:
            notes.append('Compressed Codex sessions were skipped: install zstd to include them.')
        return None, None
    p = subprocess.Popen([z, '-dcq', str(f)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    return io.TextIOWrapper(p.stdout, encoding='utf-8', errors='ignore'), p

def codex():
    base = HOME / '.codex'
    files = [f for pat in ('sessions/**/*.jsonl*', 'archived_sessions/*.jsonl*') for f in base.glob(pat)]
    for f in files:
        fh, proc = open_rollout(f)
        if not fh:
            continue
        try:
            try:
                meta = json.loads(fh.readline()).get('payload') or {}
            except ValueError:
                meta = {}
            src = meta.get('source')
            if meta.get('originator') == 'codex_exec' or isinstance(src, dict) or src in ('exec', 'mcp') or meta.get('thread_source') in ('subagent', 'automation'):
                continue
            before = ''
            for line in fh:
                if len(line) > 400000 or '"response_item"' not in line:
                    continue
                try:
                    o = json.loads(line)
                except ValueError:
                    continue
                p = o.get('payload') or {}
                if p.get('type') != 'message':
                    continue
                t = text_of(p.get('content')).strip()
                if p.get('role') == 'assistant':
                    before = t or before
                elif p.get('role') == 'user' and t and not t.startswith(INJECTED):
                    yield dict(source='codex', date=o.get('timestamp'), label=pathlib.Path(meta.get('cwd') or '').name, context=before[-450:], text=t)
        finally:
            fh.close()
            if proc:
                proc.kill()
                proc.wait()

def stamp(seconds):
    return datetime.datetime.fromtimestamp(seconds, datetime.timezone.utc).isoformat() if seconds else ''

def chatgpt(path):
    for convo in json.loads(pathlib.Path(path).read_text(encoding='utf-8')):
        turns = sorted((n['message'] for n in (convo.get('mapping') or {}).values() if n.get('message')), key=lambda m: m.get('create_time') or 0)
        before = ''
        for m in turns:
            t = ' '.join(x for x in (m.get('content') or {}).get('parts') or [] if isinstance(x, str)).strip()
            role = (m.get('author') or {}).get('role')
            if role == 'assistant':
                before = t or before
            elif role == 'user' and t:
                yield dict(source='chatgpt', date=stamp(m.get('create_time') or convo.get('create_time')), label=(convo.get('title') or '')[:60], context=before[-450:], text=t)

def text_file(path):
    # notes you hand over yourself skip the word filter
    p = pathlib.Path(path)
    when = stamp(p.stat().st_mtime)
    for block in re.split(r'\n\s*\n', p.read_text(encoding='utf-8', errors='ignore')):
        if block.strip():
            yield dict(source='file', date=when, label=p.name, context='', text=block.strip(), chosen=True)

def jsonl_file(path):
    p = pathlib.Path(path)
    for r in load_jsonl(p):
        if r.get('text'):
            yield dict(source=r.get('source') or 'file', date=r.get('date') or stamp(p.stat().st_mtime), label=r.get('label') or p.name, context=(r.get('context') or '')[-450:], text=r['text'])

sources = ([] if a.no_claude else [('Claude Code', claude_code())]) + ([] if a.no_codex else [('Codex', codex())])
sources += [('ChatGPT', chatgpt(p)) for p in a.chatgpt] + [('file', text_file(p)) for p in a.text] + [('file', jsonl_file(p)) for p in a.jsonl]

seen = set(load_state()['seen'])
read, kept, picked = collections.Counter(), collections.Counter(), {}
unrelated, known = 0, 0
for name, messages in sources:
    for m in messages:
        read[name] += 1
        chosen = m.pop('chosen', False)
        m['text'] = clean(m['text'])
        m['date'] = str(m['date'] or '')[:10]
        t = m['text']
        if m['date'] < a.since or len(t.split()) < 3 or len(t) > 12000 or agent_written(t):
            continue
        if not (a.all or chosen or could_be_design(t)):
            unrelated += 1
            continue
        key = digest(t)
        if key in seen:
            known += 1
            continue
        if key in picked:
            continue
        picked[key] = m
        kept[name] += 1

msgs = sorted(picked.values(), key=lambda m: m['date'], reverse=True)  # newest first, so a partial run covers recent taste
batches = [msgs[i:i + a.batch] for i in range(0, len(msgs), a.batch)]
for name in dict.fromkeys(n for n, _ in sources):
    print(f'{name}: {read[name]} messages read, {kept[name]} new to extract')
for n in notes:
    print(n)
chars = sum(len(m['text'][:3500]) + len(m['context']) for m in msgs)
if unrelated:
    print(f'{unrelated} messages had no design words and were skipped. --all includes them.')
if known:
    print(f'{known} messages were already read in an earlier run.')
if not batches:
    print('Nothing new to read. Stop here: the library is up to date.')
    sys.exit(0)
size = f'{chars // 4000}k' if chars >= 4000 else 'under 1k'
print(f'{len(msgs)} messages in {len(batches)} batches, {size} tokens of reading')
if a.count:
    sys.exit(0)
run = WORK / ('run-' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f'))
(run / 'batches').mkdir(parents=True)
(run / 'out').mkdir()
for i, b in enumerate(batches, 1):
    (run / 'batches' / f'{i:04d}.json').write_text(json.dumps([dict(i=j, **m) for j, m in enumerate(b)], ensure_ascii=False, indent=1), encoding='utf-8')
print(f'Wrote {run}')
