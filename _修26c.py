# -*- coding: utf-8 -*-
import re
from pathlib import Path

EN = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\英文")

# 864：目录后正文从 To Sir Percy Florence 前的 CHAPTER I 正文（"CHAPTER I." 后再出现）
p = EN / "864.txt"
t = p.read_text(encoding="utf-8")
i = t.find("CHAPTER I.", 200)
if i < 0:
    i = t.find("CHAPTER I")
print("864 body at", i, repr(t[i - 60:i + 120]))
t = t[i:]
p.write_text(t, encoding="utf-8", newline="\n")
print("864", len(re.sub(r"\s", "", t)))

# 4397：去掉尾部资源清单行
p = EN / "4397.txt"
t = p.read_text(encoding="utf-8")
t = re.sub(r"\n+\s*cutpages \(\d+K\)\s*\n?$", "", t)
p.write_text(t, encoding="utf-8", newline="\n")
print("4397 tail", repr(t[-100:]))

# 35505：去掉末尾出版社书目广告
p = EN / "35505.txt"
t = p.read_text(encoding="utf-8")
i = t.rfind("A Selection only.")
if i > 0:
    # 向前找到广告块开头的分隔
    j = t.rfind("\n\n", 0, i - 200)
    t = t[:j].rstrip(" *\n\t") + "\n"
p.write_text(t, encoding="utf-8", newline="\n")
print("35505", len(re.sub(r"\s", "", t)), repr(t[-120:]))

# 32491：去掉印刷行
p = EN / "32491.txt"
t = p.read_text(encoding="utf-8")
i = t.rfind("Printed in the United States")
if i > 0:
    t = t[:i].rstrip(" *\n\t") + "\n"
p.write_text(t, encoding="utf-8", newline="\n")
print("32491", len(re.sub(r"\s", "", t)), repr(t[-100:]))
