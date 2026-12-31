# -*- coding: utf-8 -*-
import re
from pathlib import Path

EN = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\英文")

# 28665 去掉插图说明与印刷厂尾
p = EN / "28665.txt"
t = p.read_text(encoding="utf-8")
i = t.rfind("[Illustration]")
if i > 0:
    t = t[:i].rstrip(" *\n\t") + "\n"
p.write_text(t, encoding="utf-8", newline="\n")
print("28665", len(re.sub(r"\s", "", t)), repr(t[-90:]))

# 29345 去掉尾部校对注（=bold= 标记所在）
p = EN / "29345.txt"
t = p.read_text(encoding="utf-8")
i = t.find("Passages in bold indicated")
if i > 0:
    t = t[:i].rstrip(" *\n\t") + "\n"
p.write_text(t, encoding="utf-8", newline="\n")
print("29345", len(re.sub(r"\s", "", t)), t.count("="), repr(t[-120:]))
