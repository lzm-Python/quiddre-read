# -*- coding: utf-8 -*-
import re
from pathlib import Path

EN = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\英文")
PREF = ("Produced by", "E-text prepared by", "Transcribed from", "HTML version",
        "Newly proofed", "Updated editions", "Transcriber", "Proofed by")

for gid in ["2480", "2186", "2781", "1858", "1937", "2158", "3622", "4399"]:
    p = EN / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    lines = t.split("\n")
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].lstrip("\ufeff").startswith(PREF):
        while i < len(lines) and lines[i].strip():
            i += 1
        while i < len(lines) and not lines[i].strip():
            i += 1
        t = "\n".join(lines[i:])
        p.write_text(t, encoding="utf-8", newline="\n")
    print(gid, repr(t[:60]))

p = EN / "29345.txt"
t = p.read_text(encoding="utf-8")
i = t.find("A BOOK OF VERSE")
if i > 0:
    t = t[:i].rstrip(" *\n\t") + "\n"
p.write_text(t, encoding="utf-8", newline="\n")
print("29345", len(re.sub(r"\s", "", t)), repr(t[-90:]))
