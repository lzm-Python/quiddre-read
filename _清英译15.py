# -*- coding: utf-8 -*-
import json, re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
got = json.loads((ROOT / "_新抓5.json").read_text(encoding="utf-8"))

# 2229 是德语原版 Faust；16452 与 6130 同为 Iliad，只留一部
DROP = {2229: "德语原版 Faust", 16452: "与 6130 同为 Iliad 重复"}
got = [g for g in got if g[0] not in DROP]
for gid in DROP:
    p = ROOT / "英文" / ("%d.txt" % gid)
    if p.exists():
        p.unlink()
print("剔除", DROP)

ANCH = {
    8800: "In the midway of this our mortal life",
    14591: "Again, ye approach me",
    6130: "Sing, O goddess, the anger of Achilles",
    8121: "ACT FIRST",
    4093: "ACT FIRST",
    2446: "ACT FIRST",
    6363: "ACT THE FIRST",
}

for gid, _t, _a, _c in got:
    p = ROOT / "英文" / ("%d.txt" % gid)
    t = p.read_text(encoding="utf-8")
    changed = False
    # 循环剥掉古登堡志愿者署名段
    while True:
        first, sep, rest = t.partition("\n\n")
        if first.strip().startswith("Produced by") and rest:
            t = rest.lstrip("\n"); changed = True
        else:
            break
    if gid in ANCH:
        i = t.find(ANCH[gid])
        if i < 0:
            i = t.lower().find(ANCH[gid].lower())
        if i > 0:
            t = t[i:]; changed = True
        else:
            print("  MISS", gid, ANCH[gid])
    if changed:
        p.write_text(t, encoding="utf-8", newline="\n")
    print("%5d %-36s %s" % (gid, t[:74].split("\n")[0], "(改)" if changed else ""))

json.dump(got, open(ROOT / "_新抓5.json", "w", encoding="utf-8"), ensure_ascii=False)
print("保留", len(got))
