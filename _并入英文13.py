# -*- coding: utf-8 -*-
import json, re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
got = json.loads((ROOT / "_新抓3.json").read_text(encoding="utf-8"))
for gid, title, author, _c in got:
    t = (ROOT / ("英文/%d.txt" % gid)).read_text(encoding="utf-8")
    paras = [x for x in t.split("\n\n") if x.strip()]
    print("%5d %-40s 段=%-5d %s" % (gid, title[:38], len(paras), t[:60].replace("\n", " ")))

b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
have = {x["id"] for x in b}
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
from collections import Counter
print("新增", added, "总计", len(b), "英文", Counter(x["cat"] for x in b)["英文"])
