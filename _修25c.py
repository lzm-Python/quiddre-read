# -*- coding: utf-8 -*-
import re
from pathlib import Path

EN = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\英文")

p = EN / "9830.txt"
t = p.read_text(encoding="utf-8")
i = t.find("[Transcribers note")
if i > 0:
    j = t.find("]", i) + 1
    t = t[:i] + t[j:]
t = re.sub(r"\n{3,}", "\n\n", t).strip("\n ") + "\n"
p.write_text(t, encoding="utf-8", newline="\n")
print("9830", len(re.sub(r"\s", "", t)), "Transcriber" in t)

p = EN / "624.txt"
t = p.read_text(encoding="utf-8")
i = t.find("AUTHOR'S PREFACE")
if i > 0:
    t = t[i:]
p.write_text(t, encoding="utf-8", newline="\n")
print("624", len(re.sub(r"\s", "", t)), repr(t[:80]))
