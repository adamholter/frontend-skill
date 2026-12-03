#!/usr/bin/env python3
"""Check extracted feedback and merge it into the library.

  add.py                     merge the latest run
  add.py --drop id1,id2      delete entries that turned out wrong

An entry is kept only if its quote appears word for word in a collected message, it holds no email, key or phone
number, and it is not a repeat. Batches without output stay unread and come back on the next collect.
"""
import argparse, collections, datetime, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import LIB, STATE, SURFACE, CHAR, SENT, PRIVATE, digest, latest_run, load_jsonl, load_state, norm, write_atomic

STOP = set('the a an and or of to in on for it is are be this that i you we with as at so just like do have has not but can if my me your they there'.split())

def words(t):
    return frozenset(w for w in norm(t).split() if w not in STOP)

def days(d):
    try:
        return datetime.date.fromisoformat(str(d)[:10]).toordinal()
    except ValueError:
        return 0

class Index:
    def __init__(self, rows):
        self.rows, self.inverse, self.exact = [], {}, set()
        for r in rows:
            self.add(r)

    def add(self, r):
        t, n = words(r['quote']), len(self.rows)
        self.rows.append((r, t))
        self.exact.add(norm(r['quote']))
        for w in t:
            self.inverse.setdefault(w, []).append(n)

    def repeat(self, r):
        if norm(r['quote']) in self.exact:
            return True
        t, shared = words(r['quote']), collections.Counter()
        for w in t:
            shared.update(self.inverse.get(w, []))
        for n, k in shared.items():
            other, u = self.rows[n]
            close = abs(days(other['date']) - days(r['date'])) <= 3
            if k / max(1, len(t | u)) >= .75 or (close and min(len(t), len(u)) >= 4 and k / min(len(t), len(u)) >= .8):
                return True
        return False

def check(o, batch):
    if not isinstance(o, dict):
        return None, 'not an entry'
    q = str(o.get('quote') or '').strip().strip('"')
    if len(q.split()) < 3:
        return None, 'too short'
    hits = [m for m in batch if norm(q) in norm(m['text'])]  # trust the words over the message number
    if not hits:
        return None, 'quote not in any message'
    m = next((h for h in hits if str(h['i']) == str(o.get('i'))), hits[0])
    as_list = lambda v: v if isinstance(v, list) else [v]
    e = dict(date=m['date'], quote=q, context=str(o.get('context') or '').strip(), rule=str(o.get('rule') or '').strip(),
             surface=[s for s in as_list(o.get('surface')) if s in SURFACE][:2] or ['any'],
             characteristic=[c for c in as_list(o.get('characteristic')) if c in CHAR][:3] or ['overall'],
             sentiment=o.get('sentiment') if o.get('sentiment') in SENT else 'prefer',
             reach='product' if o.get('reach') == 'product' else 'general',
             product=str(o.get('product') or '').strip()[:40], source=m['source'], ref=m.get('label') or '')
    if PRIVATE.search(json.dumps(e)):
        return None, 'private detail'
    e['id'] = digest(e['date'] + q)[:8]
    return e, None

def save(rows):
    rows.sort(key=lambda r: (r['date'], r['id']), reverse=True)
    write_atomic(LIB, ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows))

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--drop', default='')
    a = ap.parse_args()
    library = load_jsonl(LIB)
    if a.drop:
        ids = {x.strip() for x in a.drop.split(',')}
        kept = [r for r in library if r['id'] not in ids]
        save(kept)
        print(f'Removed {len(library) - len(kept)} entries. {len(kept)} left.')
        return 0
    run = latest_run()
    index, new, dropped, state, pending = Index(library), [], collections.Counter(), load_state(), 0
    seen = set(state['seen'])
    for path in sorted((run / 'batches').glob('*.json')):
        out = run / 'out' / path.name
        if not out.exists():
            pending += 1
            continue
        batch = json.loads(path.read_text(encoding='utf-8'))
        try:
            found = json.loads(out.read_text(encoding='utf-8'))
            assert isinstance(found, list)
        except (ValueError, AssertionError):
            dropped['unreadable output file'] += 1
            pending += 1
            continue
        for o in found:
            e, why = check(o, batch)
            if e and index.repeat(e):
                e, why = None, 'repeat'
            if e:
                index.add(e)
                new.append(e)
            else:
                dropped[why] += 1
        seen.update(digest(m['text']) for m in batch)
    save(library + new)
    write_atomic(STATE, json.dumps({'seen': sorted(seen)}))
    print(f'Added {len(new)} entries. Library holds {len(library) + len(new)}.')
    if dropped:
        print('Dropped: ' + ', '.join(f'{k} {v}' for k, v in dropped.most_common()))
    if pending:
        print(f'{pending} batches have no output yet.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
