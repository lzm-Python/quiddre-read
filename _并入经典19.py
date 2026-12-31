# -*- coding: utf-8 -*-
import json, re
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
got = json.loads((ROOT / "_新抓18.json").read_text(encoding="utf-8"))

for gid, title, author, _c in got:
    p = ROOT / "英文" / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    t = t.replace('_', '')
    t = re.sub(r'[ \t]+\n', '\n', t)
    t = re.sub(r'\n{3,}', '\n\n', t).strip() + '\n'
    p.write_text(t, encoding="utf-8", newline='\n')

b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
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

for gid, title, author, _c in got:
    t = (ROOT / "英文" / ("%s.txt" % gid)).read_text(encoding="utf-8")
    mid = len(t) // 2
    print("=====", gid, title[:38], len(re.sub(r'\s', '', t)))
    print("  首:", t[:110].replace("\n", " / "))
    print("  中:", t[mid:mid + 100].replace("\n", " / "))
    print("  尾:", t[-100:].replace("\n", " / "))
