# -*- coding: utf-8 -*-
import json, re
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
got = json.loads((ROOT / "_新抓5.json").read_text(encoding="utf-8"))
b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
have = {x["id"] for x in b}

added = []
for gid, title, author in got:
    bid = "en-%s" % gid
    if bid in have:
        print("已有", bid); continue
    rel = "英文/%s.txt" % gid
    n = len(re.sub(r"\s", "", (ROOT / rel).read_text(encoding="utf-8")))
    b.append({
        "id": bid, "title": title, "author": author, "chars": n, "cat": "英文",
        "source": "古登堡", "file": rel, "file_hant": rel,
        "parts": [{"label": "Original", "file": rel, "file_hant": rel, "chars": n}],
    })
    added.append((bid, title, n))

(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
print("新增", len(added), "总计", len(b), dict(Counter(x["cat"] for x in b)))
for a in added:
    print("  ", a)
