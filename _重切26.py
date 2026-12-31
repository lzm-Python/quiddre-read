# -*- coding: utf-8 -*-
import re
from pathlib import Path

EN = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\英文")
PREF = ("Produced by", "E-text prepared by", "This eBook was produced", "Transcribed from",
        "HTML version", "Newly proofed", "Updated editions", "Proofed by")


def strip_src(gid):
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
    return t


def cut_to(gid, anchor, nth=1):
    p = EN / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    pos = -1
    for _ in range(nth):
        pos = t.find(anchor, pos + 1)
        if pos < 0:
            break
    if pos < 0:
        print(gid, "MISS", anchor); return t
    t = t[pos:]
    p.write_text(t, encoding="utf-8", newline="\n")
    return t


def cut_tail(gid, anchor):
    p = EN / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    i = t.rfind(anchor)
    if i < 0:
        print(gid, "TAIL MISS", anchor); return t
    t = t[:i].rstrip(" *\n\t|+-") + "\n"
    p.write_text(t, encoding="utf-8", newline="\n")
    return t


for g in ["8157", "1840", "3629", "28988", "7048", "35505", "32233", "32491", "380"]:
    t = strip_src(g)
    print("%-6s %7d %s" % (g, len(re.sub(r"\s", "", t)), repr(t[:60])))

cut_tail("32233", "End of Project Gutenberg")
cut_tail("35505", "End of Project Gutenberg")
cut_tail("32491", "Transcriber")
cut_tail("32491", "+---")
cut_tail("55564", "LONDON: PRINTED BY WILLIAM CLOWES")

cut_to("903", "How the Black Sheep came forth from the Fold", 2)
cut_to("2845", "THE HOUSE OF LORING", 2)
cut_to("3289", "Chapter I—The Warning", 2)
cut_to("4313", "CHAPTER I\n\nTHE FOLD AND THE SHEPHERD")
cut_to("4301", "CHAPTER I\n\nA THRALL OF THRALLS")
cut_to("2350", "I. THE ADVENTURE OF WISTERIA LODGE", 1)
cut_to("139", '"THERE ARE HEROISMS ALL ROUND US"', 2)
cut_to("864", "CHAPTER I", 1)
cut_to("589", "PART I", 1)
cut_to("4397", "FORSYTE SAGA", 1)

# 4526 去 JTABLE 行
p = EN / "4526.txt"
t = p.read_text(encoding="utf-8")
t = re.sub(r"^JTABLE[^\n]*\n", "", t)
p.write_text(t, encoding="utf-8", newline="\n")
print("4526", repr(t[:40]))
