# -*- coding: utf-8 -*-
import io, json, re, urllib.request

# ---------- 1. 3207 重下并从 THE INTRODUCTION 起 ----------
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
            k += 1; continue
        if len(re.findall(r'(CHAPTER|Chapter)\s+[IVXLC0-9]', p)) >= 2:
            k += 1; continue
        if len(ROM.findall(p)) >= 3 and '.' not in p[-1:]:
            k += 1; continue
        if CH.match(p):
            c, j = 0, k
            while j < len(paras) and CH.match(paras[j]):
                c += 1; j += 1
            if c >= 3:
                k = j; continue
            if any(CH.match(x) for x in paras[k + 1: k + 4]):
                k += 1; continue
            break
        if p.startswith('CONTENTS') or p.startswith('Contents') or p.startswith('Table of Contents'):
            k += 1; continue
        if BOOK.match(p):
            k += 1; continue
        if len(p) < 40 and not re.search(r'[.!?。！？]$', p):
            k += 1; continue
        letters = [ch for ch in p if ch.isalpha()]
        if letters:
            up = sum(1 for ch in letters if ch.isupper()) / len(letters)
            if up > 0.85 and '.' not in p and len(p) < 200:
                k += 1; continue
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


raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/3207/pg3207.txt', timeout=180).read().decode('utf-8', 'replace')
txt = clean(raw)
i = txt.find('THE INTRODUCTION')
if i < 0:
    i = txt.find('Nature (the art')
st = txt.rfind('\n\n', 0, i)
st = 0 if st < 0 else st + 2
out = txt[st:]
io.open('英文/3207.txt', 'w', encoding='utf-8', newline='\n').write(out)
print('3207', len(re.sub(r'\s', '', out)), out[:110].replace('\n', ' | '))

# ---------- 2. 并入书目 ----------
got = json.load(open('_新抓.json', encoding='utf-8'))
books = json.load(open('书目.json', encoding='utf-8'))
have = {b['id'] for b in books}
added = 0
for gid, title, author, _ in got:
    bid = 'en-%d' % gid
    path = '英文/%d.txt' % gid
    t = io.open(path, encoding='utf-8').read()
    c = len(re.sub(r'\s', '', t))
    if bid in have:
        for b in books:
            if b['id'] == bid:
                b['chars'] = c
                b['parts'] = [{'label': 'Original', 'file': path, 'file_hant': path, 'chars': c}]
        continue
    books.append({
        'id': bid, 'title': title, 'author': author, 'chars': c, 'cat': '英文',
        'source': '古登堡', 'file': path, 'file_hant': path,
        'parts': [{'label': 'Original', 'file': path, 'file_hant': path, 'chars': c}]
    })
    added += 1
books.sort(key=lambda b: -b['chars'])
json.dump(books, open('书目.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('新增', added, '书目共', len(books), '英文', sum(1 for b in books if b['cat'] == '英文'))
