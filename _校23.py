# -*- coding: utf-8 -*-
import json, re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
EN = ROOT / "英文"
books = json.loads((ROOT / "_新抓6.json").read_text(encoding="utf-8"))
for gid, title, author in books:
    t = (EN / ("%s.txt" % gid)).read_text(encoding="utf-8")
    n = len(re.sub(r"\s", "", t))
    lines = [x.strip() for x in t.split("\n") if x.strip()]
    bad = [k for k in ["Gutenberg", "gutenberg.org", "Produced by", "End of Project", "Transcriber"] if k in t]
    print("%-6s %-40s %7d %s" % (gid, title[:40], n, ("BAD:" + ",".join(bad)) if bad else ""))
    print("        H: %s" % " | ".join(lines[:2])[:110])
    print("        T: %s" % lines[-1][:110])
