# -*- coding: utf-8 -*-
import json, re, urllib.request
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


def save(gid, body):
    (ROOT / '英文' / ('%d.txt' % gid)).write_text(body, encoding='utf-8', newline='\n')
    print(gid, '->', len(re.sub(r'\s', '', body)), '|', body[:110].replace('\n', ' | '))


# Tartuffe
t = fetch(2027)
hits = [m.start() for m in re.finditer(r'\nACT\s+I\b', t)]
print('2027 hits', hits[:4])
if hits:
    save(2027, paras(t[hits[0]:]))
else:
    print('2027 still MISS')

# Beowulf
t = fetch(16328)
m = re.search(r'LO,\s+praise', t)
if m:
    save(16328, paras(t[m.start():]))
else:
    hits = [x.start() for x in re.finditer(r'THE LIFE AND DEATH OF SCYLD', t)]
    print('16328 LO miss, SCYLD hits', hits[:4])
    if len(hits) >= 2:
        save(16328, paras(t[hits[1]:]))

b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
for x in b:
    if x["id"] in ("en-2027", "en-16328"):
        n = len(re.sub(r"\s", "", (ROOT / x["file"]).read_text(encoding="utf-8")))
        x["chars"] = n
        x["parts"] = [{"label": "Original", "file": x["file"], "file_hant": x["file"], "chars": n}]
        print("同步", x["id"], n)
(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
