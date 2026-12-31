# -*- coding: utf-8 -*-
import json, re, urllib.request

IDS = [
    (135, 'Les Misérables', 'Victor Hugo'),
    (599, 'Vanity Fair', 'William Makepeace Thackeray'),
    (786, 'Hard Times', 'Charles Dickens'),
    (580, 'The Pickwick Papers', 'Charles Dickens'),
    (1727, 'The Odyssey', 'Homer'),
    (1080, 'A Modest Proposal', 'Jonathan Swift'),
    (844, 'The Importance of Being Earnest', 'Oscar Wilde'),
    (521, 'Robinson Crusoe', 'Daniel Defoe'),
    (3207, 'Leviathan', 'Thomas Hobbes'),
    (1497, 'The Republic', 'Plato'),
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


got = []
for gid, title, author in IDS:
    url = 'https://www.gutenberg.org/cache/epub/%d/pg%d.txt' % (gid, gid)
    try:
        raw = urllib.request.urlopen(url, timeout=180).read().decode('utf-8', 'replace')
    except Exception as ex:
        print('fail', gid, ex)
        continue
    txt = clean(raw)
    c = len(re.sub(r'\s', '', txt))
    print('%5d  %-38s chars=%-8d  HEAD=%s' % (gid, title, c, txt[:90].replace('\n', ' | ')))
    if c < 15000:
        continue
    open('英文/%d.txt' % gid, 'w', encoding='utf-8', newline='\n').write(txt)
    got.append((gid, title, author, c))

json.dump(got, open('_新抓.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('写出', len(got))
