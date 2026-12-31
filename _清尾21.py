# -*- coding: utf-8 -*-
import re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

TAIL = {
    "2081": ["End of Project Gutenberg's The Blithedale Romance"],
    "37536": ["Note: On page 325"],
    "35451": ["Other than the addition of missing periods"],
}
for gid, keys in TAIL.items():
    p = ROOT / "英文" / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    cut = min([t.find(k) for k in keys if t.find(k) > 0] or [0])
    if cut:
        t = t[:cut].rstrip(" *\n\t") + "\n"
        p.write_text(t, encoding="utf-8", newline='\n')
        print("%6s 截尾 @%d -> %d | %s" % (gid, cut, len(re.sub(r'\s', '', t)), t[-90:].replace("\n", " / ")))

# 619 切正文
p = ROOT / "英文" / "619.txt"
t = p.read_text(encoding="utf-8")
i = t.find("Chapter I")
print("619 Chapter I @", i)
if i > 0:
    p.write_text(t[i:], encoding="utf-8", newline='\n')
    print("619 首", repr(t[i:i+160]))

# 49372 看目录后正文
p = ROOT / "英文" / "49372.txt"
t = p.read_text(encoding="utf-8")
print("49372 head", repr(t[:700]))
