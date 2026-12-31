# -*- coding: utf-8 -*-
import json, re
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
got = json.loads((ROOT / "_新抓15b.json").read_text(encoding="utf-8"))

ITAL = re.compile(r'_([^_\n]{1,160})_')

for gid, title, author, _c in got:
    p = ROOT / "英文" / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    n0 = t.count('_')
    t = ITAL.sub(r'\1', t)
    t = re.sub(r'\n{3,}', '\n\n', t)
    p.write_text(t, encoding="utf-8", newline='\n')
    print("%6s 下划线 %4d -> %4d | %s" % (gid, n0, t.count('_'), t[:70].replace("\n", " / ")))

# 去掉重复的 The Scarlet Letter（en-33，保留 25344）
b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
before = len(b)
b = [x for x in b if x["id"] != "en-33"]
f = ROOT / "英文" / "33.txt"
if f.exists():
    f.unlink()
print("书目 %d -> %d（删重复 Scarlet Letter en-33）" % (before, len(b)))

have = {x["id"] for x in b}
added = 0
for gid, title, author, _c in got:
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
    added += 1

(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
print("新增", added, "总计", len(b), Counter(x["cat"] for x in b))
