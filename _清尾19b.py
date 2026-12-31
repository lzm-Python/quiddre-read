# -*- coding: utf-8 -*-
import json, re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

# 44747 尾部附了整本目录
p = ROOT / "英文" / "44747.txt"
t = p.read_text(encoding="utf-8")
i = t.find("CONTENTS\n\nINTRODUCTION CHAPTER I A SMALL TOWN")
print("44747 idx", i)
if i > 0:
    t = t[:i].rstrip(" *\n\t") + "\n"
    p.write_text(t, encoding="utf-8", newline='\n')
print("44747", len(re.sub(r'\s', '', t)), repr(t[-160:]))

# 76513 尾部校勘记
p = ROOT / "英文" / "76513.txt"
t = p.read_text(encoding="utf-8")
for k in ["Itemized changes from the original text:", "This file uses underscores to indicate italic text."]:
    i = t.find(k)
    print("76513", k[:20], i)
    if i > 0:
        t = t[:i].rstrip(" *\n\t") + "\n"
        break
p.write_text(t, encoding="utf-8", newline='\n')
print("76513", len(re.sub(r'\s', '', t)), repr(t[-160:]))

b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
for x in b:
    if x["id"] in ("en-44747", "en-76513"):
        n = len(re.sub(r"\s", "", (ROOT / x["file"]).read_text(encoding="utf-8")))
        x["chars"] = n
        x["parts"][0]["chars"] = n
        print(x["id"], n)
(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
