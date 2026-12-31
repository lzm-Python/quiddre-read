# -*- coding: utf-8 -*-
import re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

p = ROOT / "英文" / "35451.txt"
t = p.read_text(encoding="utf-8")
print("35451 tail", repr(t[-600:]))
for k in ["Transcriber", "original text:", "Page 40"]:
    print(" ", k, [m.start() for m in re.finditer(k, t)][:4])

p = ROOT / "英文" / "49372.txt"
t = p.read_text(encoding="utf-8")
pos = [m.start() for m in re.finditer("THE FOREST OF LA SAUDRAIE", t)]
print("49372 森林", pos)
for i in pos[:4]:
    print("  @%d | %s" % (i, t[i:i+180].replace("\n", " / ")))
