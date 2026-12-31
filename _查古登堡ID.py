# -*- coding: utf-8 -*-
import re, urllib.request, urllib.parse, json

QUERIES = [
    'Aeneid', 'Decameron', 'Montaigne essays', 'Gargantua', 'Wilhelm Tell',
    'Miss Julie', 'Peer Gynt', 'Wild Duck', 'Tartuffe', 'Misanthrope',
    'Phaedo', 'Enchiridion', 'Beowulf', 'Song of Roland', 'Kalevala',
    'Arabian Nights', 'Nicomachean Ethics', 'Poetics Aristotle',
    'Confessions Augustine', 'Nibelungenlied',
]

out = {}
for q in QUERIES:
    url = 'https://www.gutenberg.org/ebooks/search/?query=' + urllib.parse.quote(q)
    try:
        html = urllib.request.urlopen(url, timeout=90).read().decode('utf-8', 'replace')
    except Exception as ex:
        print(q, 'fail', ex); continue
    items = re.findall(
        r'/ebooks/(\d+)".*?class="title">(.*?)</span>.*?class="subtitle">(.*?)</span>',
        html, re.S)
    rows = []
    for gid, title, sub in items[:4]:
        title = re.sub(r'<[^>]+>', '', title).strip()
        sub = re.sub(r'<[^>]+>', '', sub).strip()
        rows.append((gid, title[:60], sub[:40]))
    out[q] = rows
    print('##', q)
    for r in rows:
        print('   ', r)

json.dump(out, open('_搜索候选.json', 'w', encoding='utf-8'), ensure_ascii=False)
