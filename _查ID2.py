# -*- coding: utf-8 -*-
import re, urllib.request, urllib.parse, json

QUERIES = [
    'Wealth of Nations', 'Origin of Species', 'On Liberty Mill',
    'Politics Aristotle', 'Dream Psychology Freud', 'Voyage of the Beagle',
    'Social Contract Rousseau',
    'Mill on the Floss', 'Jude the Obscure', 'Return of the Native',
    'Leaves of Grass', 'Lord Jim Conrad', 'Call of the Wild',
    'Sea-Wolf London', 'Age of Innocence Wharton',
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
        rows.append((gid, title[:70], sub[:40]))
    out[q] = rows
    print('##', q)
    for r in rows:
        print('   ', r)

json.dump(out, open('_搜索候选2.json', 'w', encoding='utf-8'), ensure_ascii=False)
