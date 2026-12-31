# -*- coding: utf-8 -*-
import re
from pathlib import Path

EN = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\英文")


def cut_front(gid, anchor, first=True):
    p = EN / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    i = t.find(anchor) if first else t.rfind(anchor)
    if i < 0:
        print(gid, "MISS", anchor); return t
    y = t.rfind("\n", 0, i) + 1
    # 若锚点前面还有同一行的内容，则从锚点起
    head = t[y:i].strip()
    t = (t[y:] if not head else t[i:])
    p.write_text(t, encoding="utf-8", newline="\n")
    return t


def cut_tail(gid, anchor, keep_before=True):
    p = EN / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    i = t.rfind(anchor)
    if i < 0:
        print(gid, "TAIL MISS", anchor); return t
    t = t[:i].rstrip(" *\n\t|+-") + "\n"
    p.write_text(t, encoding="utf-8", newline="\n")
    return t


# 2021 Nostromo：去 Produced by 与尾部 End of…
p = EN / "2021.txt"
t = p.read_text(encoding="utf-8")
t = re.sub(r"^Produced by[^\n]*\n+", "", t)
t = re.split(r"End of Project Gutenberg", t)[0].rstrip(" *\n\t") + "\n"
p.write_text(t, encoding="utf-8", newline="\n")
print("2021", len(re.sub(r"\s", "", t)), repr(t[:60]))

# 1142 Typhoon
t = cut_front("1142", "TYPHOON")
t = cut_tail("1142", "THE END") if "THE END" in t else t
print("1142", len(re.sub(r"\s", "", t)), repr(t[:50]))

# 66073 Death in Venice
t = cut_front("66073", "DEATH IN VENICE")
print("66073", len(re.sub(r"\s", "", t)), repr(t[:60]))

# 28665 Sea Garden：去前置与尾部校勘表
t = cut_front("28665", "SEA GARDEN")
t = cut_tail("28665", "Transcriber's Note")
print("28665", len(re.sub(r"\s", "", t)), repr(t[-90:]))

# 29345 Mountain Interval
t = cut_front("29345", "MOUNTAIN INTERVAL")
print("29345", len(re.sub(r"\s", "", t)), repr(t[:60]))

# 7849 The Trial：去译者版权行与联系邮箱
p = EN / "7849.txt"
t = p.read_text(encoding="utf-8")
t = re.sub(r"Translation Copyright[^\n]*\n", "", t)
t = re.sub(r"Translator contact email[^\n]*\n", "", t)
t = re.sub(r"\n{3,}", "\n\n", t)
p.write_text(t, encoding="utf-8", newline="\n")
print("7849", len(re.sub(r"\s", "", t)), repr(t[:60]))

# 尾部 End of Project Gutenberg 系列
for gid in ["2186", "1858", "1937"]:
    p = EN / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    t = re.split(r"End of Project Gutenberg", t)[0].rstrip(" *\n\t") + "\n"
    p.write_text(t, encoding="utf-8", newline="\n")
    print(gid, len(re.sub(r"\s", "", t)), repr(t[-90:]))
