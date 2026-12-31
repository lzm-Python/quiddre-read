# -*- coding: utf-8 -*-
import re, urllib.request, urllib.parse, json

QUERIES = [
    'Paradise Lost Milton', 'Madame Bovary', 'Fathers and Sons Turgenev',
    'House of the Seven Gables', 'Pere Goriot Balzac', 'World as Will and Idea Schopenhauer',
    'Andersen fairy tales', 'Tom Jones Fielding', 'Tristram Shandy',
    'Vicar of Wakefield', 'North and South Gaskell', 'Cranford Gaskell',
    'Barchester Towers', 'Turn of the Screw', 'Sister Carrie',
    'Red and the Black Stendhal', 'Silas Lapham', 'Ethan Frome',
    'Age of Bronze', 'Pudd nhead Wilson', 'Billy Budd Melville',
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

json.dump(out, open('_搜索候选3.json', 'w', encoding='utf-8'), ensure_ascii=False)
