# -*- coding: utf-8 -*-
import re, urllib.request, urllib.parse, json

QUERIES = [
    'The Master of Ballantrae Stevenson', 'Weir of Hermiston Stevenson',
    'Catriona Stevenson', 'The Black Arrow Stevenson',
    'The White Company Conan Doyle', 'Sir Nigel Conan Doyle',
    'The Lost World Conan Doyle', 'His Last Bow Conan Doyle',
    'The Valley of Fear Conan Doyle', 'The Return of Sherlock Holmes',
    'Esther Waters George Moore', 'The Odd Women Gissing',
    'The Nether World Gissing', 'Born in Exile Gissing',
    'An American Tragedy Dreiser', 'The Financier Dreiser',
    'Jennie Gerhardt Dreiser', 'Dark Laughter Anderson',
    'The Triumph of the Egg Anderson', 'The Wind Among the Reeds Yeats',
    'The Wild Swans at Coole Yeats', 'The Celtic Twilight Yeats',
    'Cathay Pound', 'Lustra Pound',
    'Anna of the Five Towns Bennett', 'The Old Wives Tale Bennett',
    'The Man of Property Galsworthy', 'The Way of All Flesh Butler',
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
        rows.append((gid, title[:62], sub[:36]))
    idx[q] = rows
    print('##', q)
    for r in rows:
        print('   ', r)

json.dump(idx, open('_搜索候选7.json', 'w', encoding='utf-8'), ensure_ascii=False)
