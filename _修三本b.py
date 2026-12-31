# -*- coding: utf-8 -*-
import re, urllib.request
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")


def fetch(gid):
    raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/%d/pg%d.txt' % (gid, gid), timeout=300).read().decode('utf-8', 'replace')
    t = raw.replace('\r\n', '\n')
    s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
    e = t.find('*** END OF THE PROJECT GUTENBERG EBOOK')
    return t[t.index('\n', s) + 1:e]


def paras(t):
    out = []
    for para in re.split(r'\n\s*\n', t):
        q = re.sub(r'[ \t]*\n[ \t]*', ' ', para).strip()
        q = re.sub(r'[ \t]+', ' ', q)
        if q:
            out.append(q)
    return '\n\n'.join(out) + '\n'


for gid in (2027, 73631):
    t = fetch(gid)
    m = re.search(r'ACT I\.', t)
    if m:
        body = paras(t[m.start():])
        (ROOT / '英文' / ('%d.txt' % gid)).write_text(body, encoding='utf-8', newline='\n')
        print(gid, '->', len(re.sub(r'\s', '', body)), '|', body[:110].replace('\n', ' | '))
    else:
        print(gid, 'MISS ACT I.')

t = fetch(16328)
for kw in ('PRELUDE', 'Prelude', 'BEOWULF', 'Hrothgar', 'THE STORY OF BEOWULF', 'ARGUMENT'):
    print(kw, [m.start() for m in re.finditer(kw, t)][:5])
