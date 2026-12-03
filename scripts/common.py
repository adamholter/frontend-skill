"""Shared paths, tags and filters for the feedback library."""
import hashlib, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIB = ROOT / 'feedback' / 'entries.jsonl'
STATE = ROOT / 'feedback' / 'state.json'
WORK = ROOT / 'work'

SURFACE = ['mobile-app', 'web-app', 'landing-page', 'website', 'dashboard', 'desktop-app', 'extension', 'game', 'chat-ui', 'deck-or-doc', 'any']
CHAR = ['layout', 'color', 'typography', 'spacing', 'motion', 'copy', 'assets', 'components', 'navigation', 'interaction', 'data-viz', 'density', 'responsive', 'theme', 'consistency', 'branding', 'overall']
SENT = ['like', 'dislike', 'remove', 'prefer', 'heads-up']

# A cheap word filter, so a model only reads messages that could be about a design.
KEY = re.compile(r"""\b(designs?|designed|redesign\w*|ui|ux|interface|lay ?outs?|fonts?|typefaces?|typography|serif|colou?rs?|colou?red|colorful|gradients?|palette|dark mode|light mode|theme[sd]?|background|contrast|
spacing|padding|margins?|gaps?|white ?space|align\w*|cent(?:er|re)(?:ed|ing)?|cramped|clutter\w*|crowded|dense|minimal\w*|clean(?:er)?|sleek|polish\w*|ugly|pretty|beautiful|gorgeous|slop\w*|generic|tacky|
button|buttons|icons?|logos?|favicon|pills?|badges?|chips?|cards?|modals?|pop ?ups?|popovers?|tooltips?|drop ?downs?|menus?|sidebars?|side bar|nav\w*|header|footer|hero|banner|tabs?|toggle|slider|carousel|
scroll\w*|hover\w*|click\w*|tap\w*|swip\w*|drag\w*|animat\w*|transitions?|parallax|shader\w*|mobile|responsive|desktop|screens?|page|pages|landing|homepage|website|web ?site|dashboard|app|widget|heading\w*|subtitle|subhead\w*|
eyebrow|rounded|corners?|borders?|shadows?|glow\w*|glass\w*|emojis?|illustrations?|cut ?off|overlap\w*|truncat\w*|wrap\w*|text box|textbox|input|composer|look(?:s|ing)?|legib\w*|readab\w*|hard to read|too (?:big|small|much|wide|tall|long|bright|dark)|bigger|smaller|wider|thinner|bolder|
get rid of|remove|take out|hide|unnecessary|confus\w*|intuitive|empty state|skeleton|loading|table|charts?|graphs?|legend|axis|css|tailwind|shadcn|
helvetica|arial|inter|geist|roboto|comic sans|sans|garamond|monospace|italic|bold|uppercase|lowercase|all caps|purple|violet|beige|pastel|neon|headlines?|titles?|tiny|loud|styl\w*|visual\w*)\b""".replace('\n', ''), re.I)

# Entries that contain any of these are dropped.
PRIVATE = re.compile(r'[\w.+-]+@[\w-]+\.\w+|\b(sk|ghp|gho|xox[abp])[-_][A-Za-z0-9_-]{8,}|\bAKIA[0-9A-Z]{16}\b|\b\d{3}[-. ]\d{3}[-. ]\d{4}\b')

def norm(t):
    return re.sub(r'[^a-z0-9 ]+', '', re.sub(r'\s+', ' ', (t or '').lower().replace('’', "'").replace('-', ' '))).strip()

def digest(t):
    return hashlib.sha1(norm(t).encode()).hexdigest()[:16]

def could_be_design(t):
    return len({m.group(0).lower() for m in KEY.finditer(t)}) >= (1 if len(t) < 400 else 2)

def load_jsonl(path):
    if not path.exists():
        return []
    return [json.loads(l) for l in path.read_text(encoding='utf-8').splitlines() if l.strip()]

def write_atomic(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + '.part')
    tmp.write_text(text, encoding='utf-8')
    tmp.replace(path)

def load_state():
    return json.loads(STATE.read_text()) if STATE.exists() else {'seen': []}

def latest_run():
    runs = sorted(p for p in WORK.glob('run-*') if p.is_dir())
    if not runs:
        raise SystemExit('Nothing collected yet. Run scripts/collect.py first.')
    return runs[-1]
