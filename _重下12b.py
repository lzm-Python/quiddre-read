import json, os, re, urllib.request

IDS = [1023, 11, 1184, 12, 1232, 1257, 16, 45, 5230, 98, 996, 74]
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
            nxt = paras[k + 1: k + 4]
            if any(CH.match(x) for x in nxt):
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
byid = {b['id']: b for b in books}
for gid in IDS:
    url = 'https://www.gutenberg.org/cache/epub/%d/pg%d.txt' % (gid, gid)
    raw = urllib.request.urlopen(url, timeout=180).read().decode('utf-8', 'replace')
    txt = clean(raw)
    if gid == 74:
        i = txt.find('PREFACE')
        if 0 < i < 3000:
            txt = txt[i:]
    path = '英文/%d.txt' % gid
    open(path, 'w', encoding='utf-8').write(txt)
    c = len(re.sub(r'\s', '', txt))
    b = byid.get('en-%d' % gid)
    if b:
        b['chars'] = c
        b['parts'][0]['chars'] = c
    print(gid, len(txt), '|', txt[:70].replace('\n', '|'))

json.dump(books, open('书目.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('saved', len(books))
