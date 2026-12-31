# -*- coding: utf-8 -*-
import re
from pathlib import Path

EN = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\英文")

# 1) 去掉开头的来源说明段（Produced by / E-text prepared by / Transcribed from ...）
SRC = re.compile(r"^(Produced by|E-text prepared by|Transcribed from|HTML version|Updated editions will|Newly proofed by)[^\n]*\n")
for gid in ["2480", "2186", "2781", "1858", "1937", "2158", "3622", "4399", "28665", "17731", "974", "2021"]:
    p = EN / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    before = t
    lines = t.split("\n")
    while lines and (SRC.match(lines[0]) or not lines[0].strip()):
        lines.pop(0)
    t = "\n".join(lines)
    if t != before:
        p.write_text(t, encoding="utf-8", newline="\n")
    print(gid, repr(t[:70]))

# 2) 19500 去编者说明，从 VOLUME I 起
p = EN / "19500.txt"
t = p.read_text(encoding="utf-8")
i = t.find("VOLUME I.")
if i > 0:
    t = t[i:]
p.write_text(t, encoding="utf-8", newline="\n")
print("19500", repr(t[:70]))

# 3) 29345 去尾部广告与校注
p = EN / "29345.txt"
t = p.read_text(encoding="utf-8")
i = t.find("Transcriber Notes")
if i > 0:
    t = t[:i].rstrip(" *\n\t") + "\n"
j = t.rfind("HENRY HOLT AND COMPANY")
if j > 0:
    k = t.rfind("*       *       *       *       *", 0, j)
    t = t[:k if k > 0 else j].rstrip(" *\n\t") + "\n"
p.write_text(t, encoding="utf-8", newline="\n")
print("29345", len(re.sub(r"\s", "", t)), repr(t[-90:]))
