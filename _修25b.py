# -*- coding: utf-8 -*-
import re, urllib.request
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
EN = ROOT / "英文"


def fetch(gid):
    raw = urllib.request.urlopen("https://www.gutenberg.org/cache/epub/%s/pg%s.txt" % (gid, gid), timeout=120).read().decode("utf-8", "replace")
    raw = raw.replace("\r\n", "\n").replace("\r", "\n")
    m = re.search(r"\*\*\* ?START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*", raw)
    body = raw[m.end():] if m else raw
    cut = len(body)
    mm = re.search(r"\*\*\* ?END OF (?:THE|THIS) PROJECT GUTENBERG", body)
    if mm:
        cut = mm.start()
    return body[:cut].strip("\n ") + "\n"


# 24 重抓重切
t = fetch("24")
pos = t.find("One January day")
print("24 anchor", pos)
t = t[t.rfind("\n", 0, pos) + 1:]
(EN / "24.txt").write_text(t, encoding="utf-8", newline="\n")
print("24", len(re.sub(r"\s", "", t)), repr(t[:90]))

# 61221 尾部书评广告
p = EN / "61221.txt"
t = p.read_text(encoding="utf-8")
for k in ["This novel, taken with its three predecessors", "LONDON : EDWARD ARNOLD"]:
    i = t.rfind(k)
    if i > 2000:
        t = t[:i].rstrip(" *\n\t") + "\n"
p.write_text(t, encoding="utf-8", newline="\n")
print("61221", len(re.sub(r"\s", "", t)), repr(t[-120:]))

# 805 尾部生僻词表
p = EN / "805.txt"
t = p.read_text(encoding="utf-8")
i = t.find("Less-commonly-used")
print("805 cut", i)
if i > 2000:
    t = t[:i].rstrip(" *\n\t") + "\n"
p.write_text(t, encoding="utf-8", newline="\n")
print("805", len(re.sub(r"\s", "", t)), repr(t[-150:]))

# 1709 / 1438 / 2870 / 140
for gid, anchor in [("1709", "CHAPTER I. A MAN OF HIS DAY"),
                    ("1438", "The hands on the hall-clock pointed"),
                    ("2870", "first half of the present century"),
                    ("140", "when the ceremony was over and the carriages")]:
    p = EN / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    pos = t.rfind(anchor)
    print(gid, "anchor", anchor, pos)
    if pos < 0:
        continue
    t = t[t.rfind("\n", 0, pos) + 1:]
    p.write_text(t, encoding="utf-8", newline="\n")
    print(gid, len(re.sub(r"\s", "", t)), repr(t[:100]))
