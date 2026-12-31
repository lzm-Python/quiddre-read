# -*- coding: utf-8 -*-
import re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

# 35451 去掉作者著作列表 + 校勘记
p = ROOT / "英文" / "35451.txt"
t = p.read_text(encoding="utf-8")
for k in ["TRANSCRIBER'S NOTE", "ANDROMACHE: A Play"]:
    i = t.find(k)
    if i > 0:
        t = t[:i].rstrip(" *\n\t") + "\n"
        break
p.write_text(t, encoding="utf-8", newline='\n')
print("35451", len(re.sub(r'\s', '', t)), repr(t[-120:]))

# 49372 切到正文
p = ROOT / "英文" / "49372.txt"
t = p.read_text(encoding="utf-8")
i = t.find("THE FOREST OF LA SAUDRAIE.", 2000)
print("49372 @", i)
if i > 0:
    t = "NINETY-THREE.\n\nPART I. AT SEA.\n\nBOOK I.\n\n" + t[i:]
    p.write_text(t, encoding="utf-8", newline='\n')
    print("49372", len(re.sub(r'\s', '', t)), repr(t[:200]))
