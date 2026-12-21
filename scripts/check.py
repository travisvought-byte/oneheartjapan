"""Fail on any place missing a source, a checked date, an address, or a Japanese name/description."""
import json, re, sys, pathlib, html.parser
ROOT = pathlib.Path(__file__).resolve().parent.parent
d = json.loads((ROOT / 'data/places.json').read_text(encoding='utf-8'))
bad, seen = [], set()
for p in d['places']:
    for k in ('id', 'name', 'name_ja', 'category', 'region', 'address', 'about', 'about_ja', 'sources', 'checked'):
        if not p.get(k): bad.append(f'{p.get("id")}: missing {k}')
    if p['id'] in seen: bad.append(f'{p["id"]}: duplicate')
    seen.add(p['id'])
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', p.get('checked', '')): bad.append(f'{p["id"]}: bad checked')
    for s in p.get('sources', []):
        if not s.get('label') or not s.get('url', '').startswith('http'): bad.append(f'{p["id"]}: bad source')
for f in ROOT.glob('*.html'):
    t = f.read_text(encoding='utf-8')
    if 'gc.zgo.at/count.js' not in t: bad.append(f'{f.name}: no GoatCounter')
    if 'Heart of It All' in t: bad.append(f'{f.name}: use "the Heart of America"')
    html.parser.HTMLParser().feed(t)
print('\n'.join(bad) or 'ok'); sys.exit(1 if bad else 0)
