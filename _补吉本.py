# -*- coding: utf-8 -*-
import json, re, urllib.request, urllib.parse
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
have = {x["id"] for x in b}

url = 'https://www.gutenberg.org/ebooks/search/?query=' + urllib.parse.quote('Decline and Fall of the Roman Empire')
html = urllib.request.urlopen(url, timeout=90).read().decode('utf-8', 'replace')
rows = re.findall(r'/ebooks/(\d+)".*?class="title">(.*?)</span>.*?class="subtitle">(.*?)</span>', html, re.S)
cand = []
for gid, title, sub in rows[:8]:
    title = re.sub(r'<[^>]+>', '', title).strip()
    sub = re.sub(r'<[^>]+>', '', sub).strip()
    print(gid, '|', title[:60], '|', sub[:30])
    if 'en-%s' % gid in have:
        continue
    if any(k in title for k in ("World's Greatest Books", "Harvard Classics", "Collected Works")):
        continue
    cand.append((gid, title, sub))

CH = re.compile(r'^(CHAPTER|Chapter|ACT|Scene|BOOK|Book)\s+[IVXLC0-9]+[\.\s]')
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
        if len(re.findall(r'(CHAPTER|Chapter|BOOK|Book)\s+[IVXLC0-9]', p)) >= 2:
            k += 1; continue
        if len(ROM.findall(p)) >= 3 and '.' not in p[-1:]:
            k += 1; continue
        if CH.match(p) or re.match(r'^(BOOK|Book)\s+[IVXLC0-9]', p):
            k += 1; continue
        if len(p) < 40 and not re.search(r'[.!?]$', p):
            k += 1; continue
        letters = [ch for ch in p if ch.isalpha()]
        if letters and sum(1 for ch in letters if ch.isupper()) / len(letters) > 0.85 and len(p) < 200:
            k += 1; continue
        break
    return k


def clean(raw):
    t = raw.replace('\r\n', '\n')
    s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
    e = t.find('*** END OF THE PROJECT GUTENBERG EBOOK')
    if s > -1 and e > s:
        t = t[t.index('\n', s) + 1:e]
    lines = [l for l in t.split('\n') if not l.strip().startswith('[Illustration')]
    paras = paragraphs('\n'.join(lines))
    k = split_head(paras)
    out = '\n\n'.join(paras[k:])
    while True:
        first, sep, rest = out.partition('\n\n')
        if rest and (first.strip().startswith('Produced by') or first.strip().startswith('This etext')):
            out = rest.lstrip('\n')
        else:
            break
    return out


if cand:
    gid, title, sub = cand[0]
    raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/%s/pg%s.txt' % (gid, gid), timeout=300).read().decode('utf-8', 'replace')
    txt = clean(raw)
    n = len(re.sub(r'\s', '', txt))
    (ROOT / '英文' / ('%s.txt' % gid)).write_text(txt, encoding='utf-8', newline='\n')
    print('取用', gid, title, n, '|', txt[:90].replace('\n', ' '))
    b.append({
        "id": "en-%s" % gid, "title": title, "author": sub, "chars": n, "cat": "英文",
        "source": "古登堡", "file": "英文/%s.txt" % gid, "file_hant": "英文/%s.txt" % gid,
        "parts": [{"label": "Original", "file": "英文/%s.txt" % gid, "file_hant": "英文/%s.txt" % gid, "chars": n}],
    })
    (ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
print("总计", len(b), Counter(x["cat"] for x in b))
