# -*- coding: utf-8 -*-
import io, re, urllib.request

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


for gid, pat in [(521, r'(?i)I\s+was\s+born\s+in\s+the\s+year\s+1632'),
                 (3207, r'NATURE \(the art')]:
    raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/%d/pg%d.txt' % (gid, gid), timeout=180).read().decode('utf-8', 'replace')
    txt = clean(raw)
    m = re.search(pat, txt)
    if not m:
        print(gid, 'no anchor; head=', txt[:200].replace('\n', ' | '))
        continue
    st = txt.rfind('\n\n', 0, m.start())
    st = 0 if st < 0 else st + 2
    out = txt[st:]
    io.open('英文/%d.txt' % gid, 'w', encoding='utf-8', newline='\n').write(out)
    print(gid, 'chars', len(re.sub(r'\s', '', out)), 'HEAD=', out[:140].replace('\n', ' | '))

# 135 首句破折号补句点
t = io.open('英文/135.txt', encoding='utf-8').read()
t = t.replace('Bishop of D—— He was', 'Bishop of D——. He was', 1)
io.open('英文/135.txt', 'w', encoding='utf-8', newline='\n').write(t)
print('135', t[:100].replace('\n', ' | '))
