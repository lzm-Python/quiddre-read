# -*- coding: utf-8 -*-
import json, re
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
got = json.loads((ROOT / "_新抓15b.json").read_text(encoding="utf-8"))

for gid, title, author, _c in got:
    p = ROOT / "英文" / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    t = t.replace('_', '')
    t = re.sub(r'\n{3,}', '\n\n', t).strip() + '\n'
    p.write_text(t, encoding="utf-8", newline='\n')

b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
idx = {x["id"]: x for x in b}
for gid, title, author, _c in got:
    x = idx["en-%s" % gid]
    n = len(re.sub(r"\s", "", (ROOT / "英文" / ("%s.txt" % gid)).read_text(encoding="utf-8")))
    x["chars"] = n
    x["parts"][0]["chars"] = n

(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")

for gid, title, author, _c in got:
    t = (ROOT / "英文" / ("%s.txt" % gid)).read_text(encoding="utf-8")
    mid = len(t) // 2
    print("=====", gid, title[:40], len(re.sub(r'\s', '', t)))
    print("  首:", t[:150].replace("\n", " / "))
    print("  中:", t[mid:mid + 130].replace("\n", " / "))
    print("  尾:", t[-130:].replace("\n", " / "))
