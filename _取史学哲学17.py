# -*- coding: utf-8 -*-
import json, re, urllib.request, urllib.parse
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
have = {x["id"] for x in json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))}
TARGET = 17

QUERIES = [
    'Plutarch lives', 'Thucydides', 'Herodotus', 'Tacitus', 'Livy',
    'Xenophon', 'Cicero', 'Seneca', 'Lucretius', 'Epictetus discourses',
    'Plotinus', 'Boethius consolation', 'Cervantes exemplary novels',
    'Cellini autobiography', 'Vasari lives of the painters', 'Bacon essays',
    'Descartes discourse on method', 'Rousseau social contract',
    'Gibbon decline and fall', 'Caesar gallic war', 'Josephus', 'Suetonius',
]
BLACK = ("World's Greatest Books", "Harvard Classics", "Collected Works",
         "Complete Works", "Library of the World's Best")

CH = re.compile(r'^(CHAPTER|Chapter|ACT|Scene|BOOK|Book)\s+[IVXLC0-9]+[\.\s]')
BOOKP = re.compile(r'^(BOOK|Book|VOLUME|Volume|PART|Part)\s+[IVXLC0-9]')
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
        if len(re.findall(r'(CHAPTER|Chapter|BOOK|Book|ACT)\s+[IVXLC0-9]', p)) >= 2:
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
        if BOOKP.match(p):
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


def search(q):
    url = 'https://www.gutenberg.org/ebooks/search/?query=' + urllib.parse.quote(q)
    try:
        html = urllib.request.urlopen(url, timeout=90).read().decode('utf-8', 'replace')
    except Exception as ex:
        print('  search fail', q, ex); return []
    items = re.findall(
        r'/ebooks/(\d+)".*?class="title">(.*?)</span>.*?class="subtitle">(.*?)</span>',
        html, re.S)
    rows = []
    for gid, title, sub in items[:6]:
        title = re.sub(r'<[^>]+>', '', title).strip()
        sub = re.sub(r'<[^>]+>', '', sub).strip()
        rows.append((gid, title, sub))
    return rows


got = []
for q in QUERIES:
    if len(got) >= TARGET:
        break
    rows = search(q)
    picked = None
    for gid, title, sub in rows:
        if 'en-%s' % gid in have or any(gid == g[0] for g in got):
            continue
        if any(b in title for b in BLACK):
            continue
        picked = (gid, title, sub)
        break
    if not picked:
        print('无合适候选:', q); continue
    gid, title, sub = picked
    try:
        raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/%s/pg%s.txt' % (gid, gid), timeout=300).read().decode('utf-8', 'replace')
    except Exception as ex:
        print('  dl fail', gid, title, ex); continue
    txt = clean(raw)
    c = len(re.sub(r'\s', '', txt))
    if c < 15000:
        print('  过短', gid, title, c); continue
    (ROOT / '英文' / ('%s.txt' % gid)).write_text(txt, encoding='utf-8', newline='\n')
    got.append([gid, title, sub, c])
    print('%6s %-44s %-26s %8d | %s' % (gid, title[:42], sub[:24], c, txt[:60].replace('\n', ' ')))

json.dump(got, open(ROOT / '_新抓7.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('写出', len(got))
