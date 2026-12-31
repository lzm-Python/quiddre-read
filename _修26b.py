# -*- coding: utf-8 -*-
import re
from pathlib import Path

EN = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\英文")


def cut_to(gid, anchor, nth=1):
    p = EN / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    pos = -1
    for _ in range(nth):
        pos = t.find(anchor, pos + 1)
        if pos < 0:
            break
    if pos < 0:
        print(gid, "MISS", anchor); return
    t = t[pos:]
    p.write_text(t, encoding="utf-8", newline="\n")
    print("%-6s %7d %s" % (gid, len(re.sub(r"\s", "", t)), repr(t[:70])))


cut_to("903", "CHAPTER I. HOW THE BLACK SHEEP CAME FORTH FROM THE FOLD.")
cut_to("3289", "PART I\nThe Tragedy of Birlstone", 1)
cut_to("139", "CHAPTER I\n\n                \"There Are Heroisms All Round Us\"")

# 2350 His Last Bow：找第一章标题
p = EN / "2350.txt"
t = p.read_text(encoding="utf-8")
for m in re.finditer(r"THE ADVENTURE OF [A-Z ]+", t):
    print("2350 cand", m.start(), t[m.start():m.start() + 50])
