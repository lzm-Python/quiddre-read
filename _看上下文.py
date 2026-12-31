# -*- coding: utf-8 -*-
from pathlib import Path
ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
SPOTS = [("3300", 2700, 200), ("1228", 0, 2600), ("1228", 1800, 400),
         ("15489", 11050, 500), ("46333", 94850, 500), ("5658", 4250, 500)]
for gid, off, ln in SPOTS:
    t = (ROOT / "英文" / ("%s.txt" % gid)).read_text(encoding="utf-8")
    print("=====", gid, "off", off)
    print(repr(t[off:off + ln]))
    print()
