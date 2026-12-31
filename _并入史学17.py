# -*- coding: utf-8 -*-
import json, re
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
got = json.loads((ROOT / "_新抓7.json").read_text(encoding="utf-8"))

# 47001 是拉丁文 De Officiis，不能进英文分类
DROP = {"47001"}
got = [g for g in got if g[0] not in DROP]
for gid in DROP:
    p = ROOT / "英文" / ("%s.txt" % gid)
    if p.exists():
        p.unlink()
print("剔除拉丁文本 47001")

NOISE = ("Produced by", "This etext was produced", "[Transcriber", "BOHN'S STANDARD LIBRARY",
         "Copyright", "PRINTED", "Printed in", "Translated into English by G. C. Macaulay",
         "With Permission to CONNOP THIRLWALL")


def strip_noise(t):
    while True:
        first, sep, rest = t.partition("\n\n")
        s = first.strip()
        if rest and (s.startswith(NOISE) or (len(s) < 150 and any(k in s for k in NOISE))):
            t = rest.lstrip("\n")
        else:
            return t


for gid, title, _a, _c in got:
    p = ROOT / "英文" / ("%s.txt" % gid)
    t = strip_noise(p.read_text(encoding="utf-8"))
    if gid == "674":
        pos = [m.start() for m in re.finditer(r'THESEUS', t)]
        if len(pos) >= 2:
            t = t[pos[1] - 40 if pos[1] > 40 else pos[1]:]
    p.write_text(t, encoding="utf-8", newline="\n")
    print("%6s %-40s %8d | %s" % (gid, title[:38], len(re.sub(r'\s', '', t)), t[:90].replace("\n", " ")))

b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
have = {x["id"] for x in b}
added = 0
for gid, title, author, _c in got:
    bid = "en-%s" % gid
    if bid in have:
        continue
    f = "英文/%s.txt" % gid
    n = len(re.sub(r"\s", "", (ROOT / f).read_text(encoding="utf-8")))
    b.append({
        "id": bid, "title": title, "author": author, "chars": n, "cat": "英文",
        "source": "古登堡", "file": f, "file_hant": f,
        "parts": [{"label": "Original", "file": f, "file_hant": f, "chars": n}],
    })
    added += 1
(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
print("新增", added, "总计", len(b), Counter(x["cat"] for x in b))
