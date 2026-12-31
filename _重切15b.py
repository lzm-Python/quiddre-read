# -*- coding: utf-8 -*-
import re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

# (gid, 锚点文本, 从第几个字符开始找)
FIX = [
    ("3300",  "INTRODUCTION AND PLAN OF THE WORK", 2000),
    ("1228",  "ON THE ORIGIN OF SPECIES.", 8000),
    ("34901", "CHAPTER I", 20000),
    ("6762",  "BOOK I", 20000),
    ("15489", "DREAM PSYCHOLOGY", 11000),
    ("944",   "THE VOYAGE OF THE BEAGLE", 3000),
    ("46333", "THE SOCIAL CONTRACT", 96000),
    ("6688",  "BOOK FIRST", 2000),
    ("153",   "Part First", 1500),
    ("122",   "BOOK FIRST", 1000),
    ("5658",  "LORD JIM", 20),
    ("1074",  "CHAPTER I", 100),
]

for gid, anchor, start in FIX:
    p = ROOT / "英文" / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    i = t.find(anchor, start)
    if i < 0:
        print("MISS", gid, anchor, start); continue
    new = t[i:]
    p.write_text(new, encoding="utf-8", newline='\n')
    print("%6s 切至 %7d  %8d | %s" % (gid, i, len(re.sub(r'\s', '', new)), new[:100].replace("\n", " / ")))
