# -*- coding: utf-8 -*-
import re, urllib.request
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/2081/pg2081.txt', timeout=300).read().decode('utf-8', 'replace')
t = raw.replace('\r\n', '\n')
s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
e = t.find('*** END OF THE PROJECT GUTENBERG EBOOK')
if s > -1 and e > s:
    t = t[t.index('\n', s) + 1:e]

pos = [m.start() for m in re.finditer(r"I\. OLD MOODIE", t)]
print("出现", pos)
i = pos[1] if len(pos) > 1 else pos[0]
t = t[i:]
# 段落重排
paras = []
for p in re.split(r'\n\s*\n', t):
    q = re.sub(r'[ \t]*\n[ \t]*', ' ', p).strip()
    q = re.sub(r'[ \t]+', ' ', q)
    if q:
        paras.append(q)
out = '\n\n'.join(paras)
(ROOT / "英文" / "2081.txt").write_text(out, encoding="utf-8", newline='\n')
print(len(re.sub(r'\s', '', out)), repr(out[:220]))
