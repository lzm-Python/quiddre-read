# -*- coding: utf-8 -*-
import re, urllib.request
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/1322/pg1322.txt', timeout=300).read().decode('utf-8', 'replace')
t = raw.replace('\r\n', '\n')
s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
e = t.find('*** END OF THE PROJECT GUTENBERG EBOOK')
if s > -1 and e > s:
    t = t[t.index('\n', s) + 1:e]

i = t.find('Come, said my soul')
print('起点', i)
t = t[i:]

lines = [l.rstrip() for l in t.split('\n')]
out = []
blank = 0
for l in lines:
    if not l.strip():
        blank += 1
        if blank > 1:
            continue
    else:
        blank = 0
    out.append(l)
t = '\n'.join(out).strip() + '\n'

p = ROOT / '英文' / '1322.txt'
p.write_text(t, encoding='utf-8', newline='\n')
print('字符', len(re.sub(r'\s', '', t)), '行', t.count('\n'))
print(repr(t[:300]))
print('---尾部---')
print(repr(t[-300:]))
