# -*- coding: utf-8 -*-
import json, re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
EN = ROOT / "英文"
books = json.loads((ROOT / "_新抓5.json").read_text(encoding="utf-8"))
for gid, t, a in books:
    p = EN / ("%s.txt" % gid)
    txt = p.read_text(encoding="utf-8")
    lines = [l.strip() for l in txt.split("\n")]
    head = [l for l in lines if l][:11]
    tail = [l for l in lines if l][-3:]
    print("=== %s %s | chars %d" % (gid, t, len(re.sub(r"\s", "", txt))))
    for h in head:
        print("   > %s" % h[:95])
    print("   TAIL: %s" % " || ".join(x[:60] for x in tail))
