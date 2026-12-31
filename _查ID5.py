# -*- coding: utf-8 -*-
import re, urllib.request, urllib.parse, json

QUERIES = [
    'Winesburg Ohio Anderson', 'O Pioneers Cather', 'My Antonia Cather',
    'Sons and Lovers Lawrence', 'The Rainbow Lawrence', 'Women in Love Lawrence',
    'Howards End Forster', 'A Room with a View Forster', 'A Passage to India Forster',
    'A Portrait of the Artist as a Young Man Joyce', 'The Good Soldier Ford',
    'Main Street Sinclair Lewis', 'Babbitt Sinclair Lewis',
    'The Beautiful and Damned Fitzgerald', 'This Side of Paradise Fitzgerald',
    'The Custom of the Country Wharton', 'The House of Mirth Wharton',
    'North of Boston Frost', 'Chicago Poems Sandburg', 'Renascence Millay',
    'New Grub Street Gissing', 'The Woodlanders Hardy', 'No Name Collins',
    'The Eustace Diamonds Trollope', 'Phineas Finn Trollope',
    'The Portrait of a Lady James', 'Washington Square James',
    'Looking Backward Bellamy', 'The Jungle Sinclair',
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
        rows.append((gid, title[:66], sub[:36]))
    idx[q] = rows
    print('##', q)
    for r in rows:
        print('   ', r)

json.dump(idx, open('_搜索候选5.json', 'w', encoding='utf-8'), ensure_ascii=False)
