# -*- coding: utf-8 -*-
import re, urllib.request
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
p = ROOT / "英文" / "6593.txt"
t = p.read_text(encoding="utf-8")

head = ("Chapter i -- The introduction to the work, or bill of fare to the feast.\n\n")
if not t.startswith("Chapter i"):
    t = head + t
    p.write_text(t, encoding="utf-8", newline='\n')
print(len(re.sub(r'\s', '', t)), repr(t[:220]))
