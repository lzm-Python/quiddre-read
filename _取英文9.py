import json, os, re, urllib.request

IDS = [
    (514, 'Little Women', 'Louisa May Alcott'),
    (730, 'Oliver Twist', 'Charles Dickens'),
    (766, 'David Copperfield', 'Charles Dickens'),
    (73, 'The Red Badge of Courage', 'Stephen Crane'),
    (62, 'A Princess of Mars', 'Edgar Rice Burroughs'),
    (78, 'Tarzan of the Apes', 'Edgar Rice Burroughs'),
    (2852, 'The Hound of the Baskervilles', 'Arthur Conan Doyle'),
    (160, 'The Awakening', 'Kate Chopin'),
    (863, 'The Mysterious Affair at Styles', 'Agatha Christie'),
]
CH = re.compile(r'^(CHAPTER|Chapter|ACT|Scene)\s+[IVXLC0-9]+[\.\s]')
BOOK = re.compile(r'^(BOOK|Book|VOLUME|Volume|PART|Part)\s+[IVXLC0-9]+')
ROM = re.compile(r'\b[IVXLC]{1,6}\.')


def paragraphs(t):
    out = []
    for para in re.split(r'\n\s*\n', t):
        p = re.sub(r'[ \t]*\n[ \t]*', ' ', para).strip()
        p = re.sub(r'[ \t]+', ' ', p)
        if p:
            out.append(p)
    return out


def is_body(p):
    return len(p) > 40 and re.search(r'[.!?”"]$', p) and re.search(r'[a-z]{4}', p)


def split_head(paras):
    k = 0
    while k < min(60, len(paras)):
        p = paras[k]
        if is_body(p):
            break
        if re.search(r'\.(jpg|png)|bookcover', p, re.I):
            k += 1
            continue
        if len(re.findall(r'(CHAPTER|Chapter)\s+[IVXLC0-9]', p)) >= 2:
            k += 1
            continue
        if len(ROM.findall(p)) >= 3 and '.' not in p[-1:]:
            k += 1
            continue
        if CH.match(p):
            c, j = 0, k
            while j < len(paras) and CH.match(paras[j]):
                c += 1
                j += 1
            if c >= 3:
                k = j
                continue
            if any(CH.match(x) for x in paras[k + 1: k + 4]):
                k += 1
                continue
            break
        if p.startswith('CONTENTS') or p.startswith('Contents') or p.startswith('Table of Contents'):
            k += 1
            continue
        if BOOK.match(p):
            k += 1
            continue
        if len(p) < 40 and not re.search(r'[.!?。！？]$', p):
            k += 1
            continue
        letters = [ch for ch in p if ch.isalpha()]
        if letters:
            up = sum(1 for ch in letters if ch.isupper()) / len(letters)
            if up > 0.85 and '.' not in p and len(p) < 200:
                k += 1
                continue
        break
    return k


def clean(raw):
    t = raw.replace('\r\n', '\n')
    s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
    e = t.find('*** END OF THE PROJECT GUTENBERG EBOOK')
    if s > -1 and e > s:
        t = t[t.index('\n', s) + 1:e]
    t = re.sub(r'\[Illustration[^\]]{0,300}\]', '', t)
    lines = [l for l in t.split('\n')
             if l.strip() not in (']', '[', '[]') and not l.strip().startswith('[Illustration')]
    paras = paragraphs('\n'.join(lines))
    k = split_head(paras)
    return '\n\n'.join(paras[k:])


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
        raw = urllib.request.urlopen(url, timeout=180).read().decode('utf-8', 'replace')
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
    added.append((bid, title, c, txt[:50].replace('\n', '|')))

json.dump(books, open('书目.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('added', len(added), 'total', len(books))
for a in added:
    print(a)
