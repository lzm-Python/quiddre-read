# -*- coding: utf-8 -*-
import json, re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
raw = (ROOT / "原文/hamlet_raw.txt").read_text(encoding="utf-8").replace("\r\n", "\n")
s = raw.find("*** START OF THE PROJECT GUTENBERG EBOOK")
e = raw.find("*** END OF THE PROJECT GUTENBERG EBOOK")
t = raw[raw.index("\n", s) + 1:e]

a = t.find("HAMLET, Prince")
m = re.search(r"\nACT I\b", t[a:])
start = a + m.start()
body = t[start:]
lines = [x.strip() for x in body.split("\n") if x.strip()]
out = "\n\n".join(lines) + "\n"
(ROOT / "英文/1524.txt").write_text(out, encoding="utf-8", newline="\n")
print("段", len(lines), "字符", len(re.sub(r"\s", "", out)))
print(out[:300].replace("\n", " | "))

b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
for x in b:
    if x["id"] == "en-1787":
        n = len(re.sub(r"\s", "", out))
        x.update({"id": "en-1524", "chars": n, "file": "英文/1524.txt", "file_hant": "英文/1524.txt",
                  "parts": [{"label": "Original", "file": "英文/1524.txt", "file_hant": "英文/1524.txt", "chars": n}]})
(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
for f in ["英文/1787.txt", "原文/hamlet_raw.txt"]:
    p = ROOT / f
    if p.exists():
        p.unlink()
        print("删", f)
print("总数", len(b), "英文", sum(1 for x in b if x["cat"] == "英文"))
