# -*- coding: utf-8 -*-
import re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

# (gid, 锚点, 起始搜索位置)
FIX = [
    ("26",    "Paradise Lost\n\nBook I", 600),
    ("2413",  "MADAME BOVARY", 300),
    ("47935", 'I\n\n"Well, Peter?', 3000),
    ("77",    "HOUSE OF THE SEVEN GABLES", 14000),
    ("1237",  "FATHER GORIOT", 50),
    ("38427", "FIRST BOOK. THE WORLD AS IDEA.", 20000),
    ("1597",  "THE EMPEROR'S NEW CLOTHES", 50),
    ("6593",  "An author ought to consider", 20000),
    ("1079",  "THE LIFE and OPINIONS OF TRISTRAM SHANDY", 100),
    ("4276",  "NORTH AND SOUTH.\n\nCHAPTER I.", 200),
    ("394",   "CHAPTER I. OUR SOCIETY", 1200),
    ("5267",  "SISTER CARRIE", 300),
    ("44747", "THE RED AND THE BLACK", 15000),
    ("154",   "THE RISE OF SILAS LAPHAM", 30),
    ("102",   "A Whisper", 100),
    ("76513", "BILLY BUDD AND OTHER PROSE PIECES", 100),
]

for gid, anchor, start in FIX:
    p = ROOT / "英文" / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    i = t.find(anchor, start)
    if i < 0:
        i = t.find(anchor)
    if i < 0:
        print("MISS", gid, anchor); continue
    new = t[i:]
    p.write_text(new, encoding="utf-8", newline='\n')
    print("%6s 切至 %8d  %8d | %s" % (gid, i, len(re.sub(r'\s', '', new)), new[:95].replace("\n", " / ")))
