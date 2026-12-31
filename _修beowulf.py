# -*- coding: utf-8 -*-
import json, re, urllib.request
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/16328/pg16328.txt', timeout=300).read().decode('utf-8', 'replace')
t = raw.replace('\r\n', '\n')
s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
t = t[t.index('\n', s) + 1:]

i = t.find('THE LIFE AND DEATH OF SCYLD', 5000)
print('SCYLD @', i)
print(repr(t[max(0, i - 200):i + 400]))
if i > 0:
    body = t[max(0, i - 260):]
    out = [re.sub(r'[ \t]+', ' ', re.sub(r'[ \t]*\n[ \t]*', ' ', p)).strip() for p in re.split(r'\n\s*\n', body)]
    out = [x for x in out if x]
    body = '\n\n'.join(out) + '\n'
    (ROOT / '英文/16328.txt').write_text(body, encoding='utf-8', newline='\n')
    n = len(re.sub(r'\s', '', body))
    print('16328 ->', n, '|', body[:160].replace('\n', ' | '))
    b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
    for x in b:
        if x["id"] == "en-16328":
            x["chars"] = n
            x["parts"] = [{"label": "Original", "file": x["file"], "file_hant": x["file"], "chars": n}]
    (ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
