# -*- coding: utf-8 -*-
import json, re
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

t = (ROOT / "原文/faust14591_raw.txt").read_text(encoding="utf-8")
t = t[t.find("AN GOETHE", 20000):]
out = []
for para in re.split(r'\n\s*\n', t):
    q = re.sub(r'[ \t]*\n[ \t]*', ' ', para).strip()
    q = re.sub(r'[ \t]+', ' ', q)
    if q:
        out.append(q)
body = '\n\n'.join(out) + '\n'
(ROOT / "英文/14591.txt").write_text(body, encoding="utf-8", newline="\n")
print("14591 ->", len(re.sub(r"\s", "", body)), "|", body[:120].replace("\n", " | "))

b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
have = {x["id"] for x in b}
got = json.loads((ROOT / "_新抓5.json").read_text(encoding="utf-8"))
added = 0
for gid, title, author, _c in got:
    bid = "en-%d" % gid
    if bid in have:
        continue
    f = "英文/%d.txt" % gid
    n = len(re.sub(r"\s", "", (ROOT / f).read_text(encoding="utf-8")))
    b.append({
        "id": bid, "title": title, "author": author, "chars": n, "cat": "英文",
        "source": "古登堡", "file": f, "file_hant": f,
        "parts": [{"label": "Original", "file": f, "file_hant": f, "chars": n}],
    })
    added += 1
(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
print("新增", added, "总计", len(b), Counter(x["cat"] for x in b))
