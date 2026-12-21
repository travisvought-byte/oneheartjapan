"""Build One Heart Japan: wraps src/*.html in the site shell and generates listing pages from data/places.json."""
import json, html, re, pathlib, urllib.parse
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / 'data/places.json').read_text(encoding='utf-8'))
GC = '<script data-goatcounter="https://vhg-guide.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>'
NAV = [('ohio.html', 'Ohio &amp; Japan', 'オハイオと日本'), ('okinawa.html', 'Okinawa', '沖縄'), ('military.html', 'Military families', '米軍関係者・家族'),
       ('isshinryu.html', 'Isshin-ryū', '一心流'), ('directory.html', 'Directory', '掲載一覧'),
       ('history.html', 'History', '歴史'), ('map.html', 'Map', '地図'), ('getting-there.html', 'Getting there', '行き方'), ('know.html', 'Know before you go', '渡航前の注意')]
CAT = {'community': ('🤝', 'Community groups', '交流団体'), 'school': ('🏫', 'Schools and language', '学校・日本語'),
       'visit': ('📍', 'Places to visit', '見どころ'), 'government': ('🏛️', 'Government offices', '公的機関'),
       'garden': ('🌸', 'Japanese gardens', '日本庭園'), 'history': ('🕊️', 'History and peace memorials', '歴史・平和祈念'),
       'culture': ('🏯', 'Culture and sights', '文化・名所'), 'nature': ('🌊', 'Nature and views', '自然・絶景'),
       'family': ('🐠', 'Family fun', '家族で楽しむ'), 'food': ('🍛', 'Food (yes, CoCo Ichibanya)', 'グルメ：CoCo壱番屋と市場'),
       'shopping': ('🛍️', 'Shopping and nightlife', 'ショッピング・夜遊び'), 'military': ('🎖️', 'U.S. bases', '米軍基地'),
       'medical': ('🏥', 'Medical care and emergencies', '医療・緊急時'),
       'travel': ('✈️', 'Getting there', '渡航・旅行会社'),
       'isshinryu': ('🥋', 'Isshin-ryū and karate', '一心流・空手')}
REGION = {'japan': ('Mainland Japan', '本州など'), 'ohio': ('Ohio, the Heart of America', 'オハイオ州（アメリカのハート）'), 'usa': ('Across the United States', '全米'), 'okinawa': ('Okinawa', '沖縄')}
e = html.escape


def shell(fn, title, body):
    nav = ''.join(f'<a href="{h}"><span class="en">{a}</span><span class="ja">{b}</span></a>' for h, a, b in NAV)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | One Heart Japan</title>
<meta name="description" content="One Heart Japan: a free bilingual guide from Ohio, the Heart of America, to Japan and Okinawa.">
<link rel="stylesheet" href="style.css"><script src="site.js"></script>{GC}</head>
<body data-l="en"><a class="skip" href="#main">Skip to content / 本文へスキップ</a>
<header><a class="brand" href="index.html"><span aria-hidden="true">●</span> One Heart Japan</a>
<nav aria-label="Main">{nav}</nav>
<button class="lang" id="lang" type="button" lang="ja">日本語</button></header>
<main id="main">
{body}
<p><a class="share" id="line" href="https://social-plugins.line.me/lineit/share?url=https%3A%2F%2Foneheartjapan.com%2F' + fn + '">LINE<span class="en"> share</span><span class="ja">で送る</span></a></p>
</main>
<footer><p class="en">One Heart Japan, from Ohio, the Heart of America, to the Heart of Japan. Built by Travis Vought, a U.S. Marine veteran who lived in Japan. Every listing links its sources and the date checked. Corrections or a place to add: travis@vethomeguard.org</p>
<p class="ja">One Heart Japan：アメリカのハート、オハイオ州から日本の心へ。日本在住経験のある米海兵隊退役軍人トラビス・ヴォートが運営。掲載情報はすべて出典と確認日付き。訂正・掲載のご依頼はこちらへ：travis@vethomeguard.org</p>
<p><a href="https://travisvought.com">travisvought.com</a> · <a href="https://guide.vethomeguard.org"><span class="en">Veterans guide</span><span class="ja">退役軍人ガイド</span></a> · <a href="https://mobilitytalk.org"><span class="en">Accessible travel (Mobility Talk)</span><span class="ja">バリアフリー旅行情報</span></a> · <a href="https://yogamomtalk.com"><span class="en">Mothers and families</span><span class="ja">ママと家族のための情報</span></a> · <a href="https://earthrules.org"><span class="en">Life skills (Earth Rules)</span><span class="ja">生活の知恵</span></a> · <a href="https://ninas-map.com"><span class="en">Native resources (Nina's Map)</span><span class="ja">アメリカ先住民の情報</span></a></p></footer>
</body></html>
'''


def card(p):
    icon, en, ja = CAT[p['category']]
    maps = 'https://www.google.com/maps/search/?api=1&query=' + urllib.parse.quote(p['address'])
    rows = [f'<p class="addr"><span aria-hidden="true">📍</span><span class="sr">Address: </span> <span class="en">{e(p["address"])}</span><span class="ja">{e(p.get("address_ja", p["address"]))}</span> · <a href="{maps}"><span class="en">Map</span><span class="ja">地図</span></a></p>']
    if p.get('phone'):
        rows.append(f'<p><span aria-hidden="true">☎️</span><span class="sr">Phone: </span> <a href="tel:{e(p["phone"])}">{e(p["phone"])}</a></p>')
    if p.get('email'):
        rows.append(f'<p><span aria-hidden="true">✉️</span><span class="sr">Email: </span> <a href="mailto:{e(p["email"])}">{e(p["email"])}</a></p>')
    if p.get('web'):
        rows.append(f'<p><span aria-hidden="true">🌐</span> <a href="{e(p["web"])}"><span class="en">Website</span><span class="ja">公式サイト</span></a></p>')
    src = ' · '.join(f'<a href="{e(s["url"])}">{e(s["label"])}</a>' for s in p['sources'])
    return f'''<article class="card listing" id="{p["id"]}"><p class="tag"><span aria-hidden="true">{icon}</span> <span class="en">{en}</span><span class="ja">{ja}</span></p>
<h3><span class="en">{e(p["name"])}</span><span class="ja">{e(p["name_ja"])}</span></h3>
<p class="en">{e(p["about"])}</p><p class="ja">{e(p["about_ja"])}</p>
{''.join(rows)}
<p class="src"><span class="en">Sources</span><span class="ja">出典</span>: {src}. <span class="en">Checked</span><span class="ja">確認日</span> {p["checked"]}</p></article>'''


def listing(places):
    return '<div class="cards">' + ''.join(card(p) for p in places) + '</div>'


def generated():
    P = DATA['places']
    out = {}
    body = ['<h1><span class="en">Directory</span><span class="ja">掲載一覧</span></h1>',
            '<p class="en">Every place with its real address and the sources it came from. Know one we should add? Email travis@vethomeguard.org.</p>',
            '<p class="ja">すべて実在の住所と出典を記載しています。掲載希望・情報提供は travis@vethomeguard.org までご連絡ください。</p>']
    for r, (en, ja) in REGION.items():
        rp = [p for p in P if p['region'] == r]
        body.append(f'<h2><span class="en">{en}</span><span class="ja">{ja}</span> <span class="count">({len(rp)})</span></h2>')
        for c, (icon, cen, cja) in CAT.items():
            cp = [p for p in rp if p['category'] == c]
            if cp:
                body.append(f'<h3 class="cathead"><span aria-hidden="true">{icon}</span> <span class="en">{cen}</span><span class="ja">{cja}</span></h3>' + listing(cp))
    out['directory.html'] = ('Directory', '\n'.join(body))
    return out



def events_html(fn='events.json'):
    ev = json.loads((ROOT / 'data' / fn).read_text(encoding='utf-8'))['events']
    out = []
    for x in ev:
        src = ' · '.join(f'<a href="{e(s["url"])}">{e(s["label"])}</a>' for s in x['sources'])
        out.append(f'''<article class="card listing" id="ev-{x["id"]}"><p class="tag"><span aria-hidden="true">🎉</span> <span class="en">{e(x.get("when",""))}</span><span class="ja">{e(x.get("when_ja") or x.get("when",""))}</span></p>
<h3><span class="en">{e(x["name"])}</span><span class="ja">{e(x.get("name_ja") or x["name"])}</span></h3>
<p class="en">{e(x.get("about",""))}</p><p class="ja">{e(x.get("about_ja") or "")}</p>
{f'<p>📍 {e(x["where"])}</p>' if x.get("where") else ''}
<p class="src"><span class="en">Sources</span><span class="ja">出典</span>: {src}</p></article>''')
    return '<div class="cards">' + ''.join(out) + '</div>'


def map_page():
    pts = [{'id': p['id'], 'n': p['name'], 'nj': p['name_ja'], 'a': p['address'], 'c': CAT[p['category']][0] + ' ' + CAT[p['category']][1], 'lat': p['lat'], 'lon': p['lon']} for p in DATA['places'] if 'lat' in p]
    total = len(DATA['places'])
    body = f"""<h1><span class="en">Map</span><span class="ja">地図</span></h1>
<p class="en">{len(pts)} of {total} places are pinned so far. A pin goes on only when we have coordinates for the real street address, never a city center; every other place has a Map link on its card in the <a href="directory.html">directory</a>.</p>
<p class="ja">全{total}件中{len(pts)}件を地図に表示しています。住所から正確な位置を確認できた場所のみ表示しています。</p>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">
<div id="map" role="region" aria-label="Map of places" style="height:70vh;border-radius:10px;border:1px solid #e5e1d8"></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>
<script>
var P={json.dumps(pts, ensure_ascii=False)};
var m=L.map('map').setView([26.33,127.8],9);
L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{maxZoom:18,attribution:'&copy; OpenStreetMap contributors'}}).addTo(m);
var g=[];P.forEach(function(p){{L.marker([p.lat,p.lon],{{title:p.n}}).addTo(m).bindPopup(function(){{var ja=document.body.getAttribute('data-l')==='ja';var d=document.createElement('div');var s=document.createElement('strong');s.textContent=ja?p.nj:p.n;d.appendChild(s);d.appendChild(document.createElement('br'));d.appendChild(document.createTextNode(p.c+' · '+p.a));d.appendChild(document.createElement('br'));var a=document.createElement('a');a.href='directory.html#'+p.id;a.textContent=ja?'詳細':'Details';d.appendChild(a);return d;}});g.push([p.lat,p.lon]);}});
var ok=g.filter(function(x){{return x[1]>100;}});if(ok.length)m.fitBounds(ok,{{padding:[30,30]}});
var btn=document.createElement('p');btn.innerHTML='<button type="button" class="lang" id="ohio-view">Show Ohio / オハイオを表示</button> <button type="button" class="lang" id="oki-view">Show Okinawa / 沖縄を表示</button>';document.getElementById('map').before(btn);
document.getElementById('ohio-view').onclick=function(){{var o=g.filter(function(x){{return x[1]<0;}});if(o.length)m.fitBounds(o,{{padding:[30,30]}});}};document.getElementById('oki-view').onclick=function(){{if(ok.length)m.fitBounds(ok,{{padding:[30,30]}});}};
</script>
<h2><span class="en">Pinned places</span><span class="ja">地図に表示している場所</span></h2>
<ul>""" + ''.join(f'<li><a href="directory.html#{p["id"]}">{e(p["n"])}</a> ({e(p["c"])})</li>' for p in pts) + '</ul>'
    return body


def main():
    pages = {}
    for f in sorted((ROOT / 'src').glob('*.html')):
        t = f.read_text(encoding='utf-8')
        title = re.match(r'<!-- title: (.*?) -->', t).group(1)
        body = re.sub(r'^<!--.*?-->\n', '', t)
        # {{list:region:category}} expands to listing cards
        body = re.sub(r'\{\{list:(\w+):(\w+)\}\}', lambda m: listing([p for p in DATA['places'] if p['region'] == m.group(1) and (m.group(2) == 'all' or p['category'] == m.group(2))]), body)
        body = body.replace('{{events}}', events_html()).replace('{{ohio_events}}', events_html('ohio_events.json'))
        pages[f.name] = (title, body)
    pages.update(generated())
    pages['map.html'] = ('Map', map_page())
    for fn, (title, body) in pages.items():
        (ROOT / fn).write_text(shell(fn, title, body), encoding='utf-8')
    sm = ''.join(f'<url><loc>https://oneheartjapan.com/{fn}</loc></url>' for fn in sorted(pages))
    (ROOT / 'sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    print(f'{len(pages)} pages, {len(DATA["places"])} places')


if __name__ == '__main__':
    main()
