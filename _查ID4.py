# -*- coding: utf-8 -*-
import re, urllib.request, urllib.parse, json

QUERIES = [
    'The Warden Trollope', 'Mary Barton Gaskell', 'Oblomov Goncharov',
    'Dead Souls Gogol', 'Henry Esmond Thackeray', 'Daniel Deronda Eliot',
    'Romola Eliot', 'Typee Melville', 'Last of the Mohicans Cooper',
    'Blithedale Romance Hawthorne', 'Sketch Book Irving',
    'Notes from the Underground Dostoevsky', 'The House of the Dead Dostoevsky',
    'A House of Gentlefolk Turgenev', 'On the Eve Turgenev',
    'Don Juan Byron', 'Prometheus Unbound Shelley', 'Peer Gynt Ibsen',
    'Oedipus Rex Sophocles', 'Medea Euripides', 'Ninety-Three Hugo',
    'Germinal Zola', 'The Possessed Dostoevsky', 'Under the Greenwood Tree Hardy',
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
    for gid, title, sub in items[:3]:
        title = re.sub(r'<[^>]+>', '', title).strip()
        sub = re.sub(r'<[^>]+>', '', sub).strip()
        rows.append((gid, title[:66], sub[:36]))
    out[q] = rows
    print('##', q)
    for r in rows:
        print('   ', r)

json.dump(out, open('_搜索候选4.json', 'w', encoding='utf-8'), ensure_ascii=False)
