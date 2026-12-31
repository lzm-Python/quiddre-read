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


cut_to("2021", "CHAPTER ONE", 1)
cut_to("6378", "PART ONE", 2)
cut_to("2500", "THE SON OF THE BRAHMAN", 2)
cut_to("1280", "Altman, Herman", 2)
cut_to("2781", "HOW THE WHALE GOT HIS THROAT", 2)
cut_to("1858", "LESPETH", 2)
cut_to("1937", "How Fear Came", 2)
cut_to("3045", "CHAPTER I.", 1)
cut_to("2158", "CHAPTER I", 1)
cut_to("3166", "CHAPTER I", 1)
cut_to("3622", "CHAPTER I", 1)
cut_to("19500", "CHAPTER I.", 3)
