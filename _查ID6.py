# -*- coding: utf-8 -*-
import re, urllib.request, urllib.parse, json

QUERIES = [
    'Nostromo Conrad', 'The Secret Agent Conrad', 'Under Western Eyes Conrad',
    'Typhoon Conrad', 'The Nigger of the Narcissus Conrad', 'Victory Conrad',
    'Kim Kipling', 'The Jungle Book Kipling', 'Captains Courageous Kipling',
    'Just So Stories Kipling', 'Plain Tales from the Hills Kipling',
    'The Last Chronicle of Barset Trollope', 'The Prime Minister Trollope',
    'Doctor Thorne Trollope', 'Can You Forgive Her Trollope',
    'The Trial Kafka', 'Death in Venice Mann', 'Siddhartha Hesse',
    'Mountain Interval Frost', 'Chicago Poems Sandburg',
    'A Few Figs from Thistles Millay', 'Prufrock and Other Observations Eliot',
    'Spoon River Anthology Masters', 'Sea Garden H. D.',
]

idx = {}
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
        rows.append((gid, title[:66], sub[:38]))
    idx[q] = rows
    print('##', q)
    for r in rows:
        print('   ', r)

json.dump(idx, open('_搜索候选6.json', 'w', encoding='utf-8'), ensure_ascii=False)
