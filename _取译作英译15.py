# -*- coding: utf-8 -*-
import json, re, urllib.request
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
have = {x["id"] for x in json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))}
want = 15

POOL = [
    (8800, 'The Divine Comedy', 'Dante Alighieri'),
    (1004, 'The Inferno', 'Dante Alighieri'),
    (2229, 'Faust', 'Johann Wolfgang von Goethe'),
    (14591, 'Faust', 'Johann Wolfgang von Goethe'),
    (6130, 'The Iliad', 'Homer'),
    (16452, 'The Iliad', 'Homer'),
    (227, 'The Aeneid', 'Virgil'),
    (8121, 'Ghosts', 'Henrik Ibsen'),
    (4093, 'Hedda Gabler', 'Henrik Ibsen'),
    (8080, 'The Wild Duck', 'Henrik Ibsen'),
    (3021, 'Peer Gynt', 'Henrik Ibsen'),
    (2446, 'An Enemy of the People', 'Henrik Ibsen'),
    (8497, 'Miss Julie', 'August Strindberg'),
    (2020, 'Tartuffe', 'Moliere'),
    (2022, 'The Misanthrope', 'Moliere'),
    (9070, 'The Imaginary Invalid', 'Moliere'),
    (2527, 'The Sorrows of Young Werther', 'Johann Wolfgang von Goethe'),
    (6784, 'Wilhelm Tell', 'Friedrich Schiller'),
    (6363, 'Life Is a Dream', 'Pedro Calderon de la Barca'),
    (7700, 'Lysistrata', 'Aristophanes'),
    (7975, 'The Birds', 'Aristophanes'),
    (7998, 'The Frogs', 'Aristophanes'),
    (1600, 'Symposium', 'Plato'),
    (1656, 'Phaedo', 'Plato'),
    (10661, 'The Enchiridion', 'Epictetus'),
    (2130, 'Utopia', 'Thomas More'),
    (9371, 'The Praise of Folly', 'Desiderius Erasmus'),
    (3600, 'Essays', 'Michel de Montaigne'),
    (3725, 'The Decameron', 'Giovanni Boccaccio'),
    (1200, 'Gargantua and Pantagruel', 'Francois Rabelais'),
]

CH = re.compile(r'^(CHAPTER|Chapter|ACT|Scene)\s+[IVXLC0-9]+[\.\s]')
BOOK = re.compile(r'^(BOOK|Book|VOLUME|Volume|PART|Part)\s+[IVXLC0-9]')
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


got = []
for gid, title, author in POOL:
    if len(got) >= want:
        break
    if 'en-%d' % gid in have:
        print('skip(已有)', gid, title); continue
    try:
        raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/%d/pg%d.txt' % (gid, gid), timeout=180).read().decode('utf-8', 'replace')
    except Exception as ex:
        print('fail', gid, title, ex); continue
    m = re.search(r'Title:\s*(.+)', raw[:4000])
    real = m.group(1).strip() if m else '(无标题行)'
    key = re.sub(r'[^a-z]', '', title.lower())[:12]
    if key not in re.sub(r'[^a-z]', '', real.lower()):
        print('标题不符', gid, '想要:', title, '| 实际:', real[:60]); continue
    txt = clean(raw)
    c = len(re.sub(r'\s', '', txt))
    if c < 15000:
        print('过短', gid, c); continue
    if (ROOT / '英文' / ('%d.txt' % gid)).exists() and 'en-%d' % gid in have:
        print('已存在文件跳过', gid); continue
    open(ROOT / '英文' / ('%d.txt' % gid), 'w', encoding='utf-8', newline='\n').write(txt)
    got.append([gid, title, author, c])
    print('%5d %-34s chars=%-8d HEAD=%s' % (gid, title, c, txt[:70].replace('\n', ' | ')))

json.dump(got, open(ROOT / '_新抓5.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('写出', len(got), '/ 目标', want)
