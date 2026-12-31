# -*- coding: utf-8 -*-
import json, re
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
got = json.loads((ROOT / "_新抓6.json").read_text(encoding="utf-8"))

ANCH = {73631: ("ACT FIRST", 0), 2027: ("ACT I", 1), 16328: ("PRELUDE", 0)}
NOISE = ("Produced by", "[Transcriber", "Copyright", "PRINTED", "Printed in", "The Library of Liberal Arts")


def strip_noise(t):
    while True:
        first, sep, rest = t.partition("\n\n")
        s = first.strip()
        if rest and (s.startswith(NOISE) or (len(s) < 120 and any(k in s for k in ("Copyright", "PRINTED", "Printed in")))):
            t = rest.lstrip("\n")
        else:
            return t


for gid, title, _a, _c in got:
    p = ROOT / "英文" / ("%d.txt" % gid)
    t = p.read_text(encoding="utf-8")
    t = strip_noise(t)
    if gid in ANCH:
        kw, nth = ANCH[gid]
        pos = [m.start() for m in re.finditer(kw, t)]
        if len(pos) > nth:
            t = t[pos[nth]:]
        else:
            print("  MISS", gid, kw, len(pos))
    p.write_text(t, encoding="utf-8", newline="\n")
    n = len(re.sub(r"\s", "", t))
    print("%6d %-40s %8d | %s" % (gid, title[:38], n, t[:100].replace("\n", " ")))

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
print("新增", added, "总计", len(b), Counter(x["cat"] for x in b))
