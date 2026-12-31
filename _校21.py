# -*- coding: utf-8 -*-
import json, re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
got = json.loads((ROOT / "_新抓21.json").read_text(encoding="utf-8"))

NOISE_TAIL = ["End of the Project Gutenberg", "End of Project Gutenberg",
              "*** END OF", "THE END.", "The End", "\n\nFINIS"]

for gid, title, author, _c in got:
    p = ROOT / "英文" / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    t = t.replace('_', '')
    t = re.sub(r'[ \t]+\n', '\n', t)
    t = re.sub(r'\n{3,}', '\n\n', t).strip() + '\n'
    p.write_text(t, encoding="utf-8", newline='\n')

for gid, title, author, _c in got:
    t = (ROOT / "英文" / ("%s.txt" % gid)).read_text(encoding="utf-8")
    mid = len(t) // 2
    print("=====", gid, title[:38], len(re.sub(r'\s', '', t)))
    print("  首:", t[:100].replace("\n", " / "))
    print("  尾:", t[-110:].replace("\n", " / "))
