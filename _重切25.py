# -*- coding: utf-8 -*-
import json, re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
EN = ROOT / "英文"

FRONT = {
    "416": ("THE BOOK OF THE GROTESQUE", 2),
    "24": ("PART I", 2),
    "217": ("PART ONE", 2),
    "28948": ("The Brangwens had lived", 1),
    "4240": ("Ursula and Gudrun Brangwen sat", 1),
    "2641": ("The Signora had no business", 1),
    "61221": ("Except for the Marabar", 1),
    "4217": ("Once upon a time and a very good time", 1),
    "2775": ("THIS is the saddest story", 1),
    "543": ("CHAPTER I", 1),
    "1156": ("The towers of Zenith", 1),
    "9830": ("In 1913, when Anthony Patch", 1),
    "805": ("Amory Blaine inherited from his mother", 1),
    "11052": ("Undine Spragg--how can you", 1),
    "3026": ("THE PASTURE", 1),
    "109": ("All I could see from where I stood", 2),
    "1709": ("Part One", 2),
    "482": ("The rambler who", 1),
    "1438": ("COMING HOME FROM THE SEA", 1),
    "7381": ("It was admitted by all her friends", 1),
    "18000": ("Dr. Finn, of Killaloe", 1),
    "2870": ("During a portion of the first half", 1),
    "624": ("LOOKING BACKWARD", 1),
    "140": ("It was four o'clock when the ceremony", 1),
}

TAIL = {
    "61221": "LONDON : EDWARD ARNOLD",
    "805": "Less-commonly-used 8-bit word forms",
    "28948": "THE END",
}

books = json.loads((ROOT / "_新抓5.json").read_text(encoding="utf-8"))
for gid, title, author in books:
    p = EN / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    if gid in FRONT:
        anchor, nth = FRONT[gid]
        pos = -1
        for _ in range(nth):
            pos = t.find(anchor, pos + 1)
            if pos < 0:
                break
        if pos < 0:
            print(gid, "ANCHOR MISS", anchor); continue
        # 回退到该行行首
        t = t[max(0, t.rfind("\n", 0, pos) + 1):]
    if gid in TAIL:
        k = t.rfind(TAIL[gid])
        if k > 2000:
            t = t[:k].rstrip(" *\n\t") + "\n"
    t = re.sub(r"\n{3,}", "\n\n", t)
    p.write_text(t, encoding="utf-8", newline="\n")
    lines = [x.strip() for x in t.split("\n") if x.strip()]
    print("== %s %-40s %7d" % (gid, title[:40], len(re.sub(r"\s", "", t))))
    print("   HEAD: " + " | ".join(lines[:3])[:140])
    print("   TAIL: " + " | ".join(lines[-2:])[:120])
