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


# Iliad：正文 BOOK I 段以 "BOOK I." 独立成段
t = fetch(6130)
hits = [m.start() for m in re.finditer(r'\nBOOK I\.\n', t)]
print('6130 BOOK I. hits', hits)
i = hits[-1]
body = paras(t[i:])
(ROOT / '英文/6130.txt').write_text(body, encoding='utf-8', newline='\n')
print('6130 ->', len(re.sub(r'\s', '', body)), '|', body[:150].replace('\n', ' | '))

# Faust：正文 SCENE I. NIGHT 之后紧跟独白
t = fetch(14591)
hits = [m.start() for m in re.finditer(r'SCENE I\. NIGHT', t)]
print('14591 SCENE I hits', hits)
i = hits[-1]
body = paras(t[i:])
(ROOT / '英文/14591.txt').write_text(body, encoding='utf-8', newline='\n')
print('14591 ->', len(re.sub(r'\s', '', body)), '|', body[:150].replace('\n', ' | '))
