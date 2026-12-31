# -*- coding: utf-8 -*-
import json, re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
got = json.loads((ROOT / "_新抓18.json").read_text(encoding="utf-8"))

for gid, title, _a, _c in got:
    t = (ROOT / "英文" / ("%s.txt" % gid)).read_text(encoding="utf-8")
    paras = t.split("\n\n")
    print("=====", gid, title[:44], "段数", len(paras))
    for i, p in enumerate(paras[:8]):
        print("  [%d] %s" % (i, p[:110].replace("\n", " / ")))
