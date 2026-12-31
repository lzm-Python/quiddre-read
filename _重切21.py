# -*- coding: utf-8 -*-
import re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

FIX = [
    ("619",   "THE WARDEN", 0),
    ("2153",  "MARY BARTON", 500),
    ("54700", "OBLOMOV", 0),
    ("1081",  "DEAD SOULS", 5000),
    ("7469",  "DANIEL DERONDA.", 200),
    ("24020", "PROEM.", 200),
    ("1900",  "TYPEE\n\nCHAPTER ONE", 1000),
    ("940",   "CHAPTER I.", 5000),
    ("2081",  "The Blithedale Romance", 100),
    ("2048",  "THE SKETCH-BOOK OF GEOFFREY CRAYON, GENT.", 300),
    ("600",   "PART I Underground", 0),
    ("37536", "THE HOUSE", 100),
    ("5721",  "Chapter I", 0),
    ("6902",  "On one of the hottest days", 10000),
    ("21700", "DEDICATION", 100),
    ("35451", "THE MEDEA OF EURIPIDES", 100),
    ("49372", "NINETY-THREE.", 200),
    ("56528", "PART ONE\n\nCHAPTER I", 1000),
    ("8117",  '"Strike me dead', 200),
    ("2662",  "PART THE FIRST", 1000),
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
    print("%6s 切至 %8d %8d | %s" % (gid, i, len(re.sub(r'\s', '', new)), new[:90].replace("\n", " / ")))
