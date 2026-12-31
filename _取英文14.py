import json, os, re, urllib.request

IDS = [
    (768, 'Wuthering Heights', 'Emily Brontë'),
    (43, 'The Strange Case of Dr. Jekyll and Mr. Hyde', 'Robert Louis Stevenson'),
    (120, 'Treasure Island', 'Robert Louis Stevenson'),
    (76, 'Adventures of Huckleberry Finn', 'Mark Twain'),
    (74, 'The Adventures of Tom Sawyer', 'Mark Twain'),
    (2591, "Grimm's Fairy Tales", 'Jacob and Wilhelm Grimm'),
    (16, 'Peter Pan', 'J. M. Barrie'),
    (219, 'Heart of Darkness', 'Joseph Conrad'),
    (12, 'Through the Looking-Glass', 'Lewis Carroll'),
    (2542, "A Doll's House", 'Henrik Ibsen'),
    (1998, 'Thus Spoke Zarathustra', 'Friedrich Nietzsche'),
    (2600, 'War and Peace', 'Leo Tolstoy'),
    (1952, 'The Yellow Wallpaper', 'Charlotte Perkins Gilman'),
    (1023, 'Bleak House', 'Charles Dickens'),
]

def clean(t):
    t = t.replace('\r\n', '\n')
    s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
    e = t.find('*** END OF THE PROJECT GUTENBERG EBOOK')
    if s > -1 and e > s:
        t = t[t.index('\n', s) + 1:e]
    t = re.sub(r'\[Illustration[^\]]{0,300}\]', '', t)
    lines = [l for l in t.split('\n') if l.strip() not in (']', '[', '[]') and not l.strip().startswith('[Illustration')]
    # 删前置目录块
    j = 0
    while j < len(lines):
        s2 = lines[j].strip()
        if s2 == '':
            j += 1
            continue
        if len(s2) < 60 and not re.search(r'[.!?。！？]$', s2):
            j += 1
            continue
        break
    if j >= 8:
        lines = lines[j:]
    # 从第一章起
    lim = int(len(lines) * 0.25)
    for i, l in enumerate(lines[:lim]):
        if re.match(r'^\s*(CHAPTER|Chapter|BOOK|Book|PART|Part)\s+(I|1)[\.\s]', l) and i >= 5:
            head = [x for x in lines[:i] if x.strip()]
            if len(head) >= 3:
                lines = lines[i:]
            break
    txt = '\n'.join(lines).strip()
    # 段落重排
    out = []
    for para in re.split(r'\n\s*\n', txt):
        p = re.sub(r'[ \t]*\n[ \t]*', ' ', para).strip()
        p = re.sub(r'[ \t]+', ' ', p)
        if p:
            out.append(p)
    return '\n\n'.join(out)

books = json.load(open('书目.json', encoding='utf-8'))
have = {b['id'] for b in books}
added = []
for gid, title, author in IDS:
    bid = 'en-%d' % gid
    if bid in have:
        print('skip', bid)
        continue
    url = 'https://www.gutenberg.org/cache/epub/%d/pg%d.txt' % (gid, gid)
    try:
        raw = urllib.request.urlopen(url, timeout=120).read().decode('utf-8', 'replace')
    except Exception as ex:
        print('fail', gid, ex)
        continue
    txt = clean(raw)
    if len(txt) < 15000:
        print('short', gid, len(txt))
        continue
    path = '英文/%d.txt' % gid
    open(path, 'w', encoding='utf-8').write(txt)
    c = len(re.sub(r'\s', '', txt))
    books.append({
        'id': bid, 'title': title, 'author': author, 'chars': c, 'cat': '英文',
        'source': '古登堡', 'file': path, 'file_hant': path,
        'parts': [{'label': 'Original', 'file': path, 'file_hant': path, 'chars': c}]
    })
    added.append((bid, title, c, len(txt)))

json.dump(books, open('书目.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('added', len(added), 'total', len(books))
for a in added:
    print(a)
