# -*- coding: utf-8 -*-
"""把 译作.json 里的自译作品并入 书目.json（在 合并书目v4.py 之后运行）"""
import json
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
BOOKS = ROOT / "书目.json"
TRANS = ROOT / "译作.json"

books = json.loads(BOOKS.read_text(encoding="utf-8"))
tr = json.loads(TRANS.read_text(encoding="utf-8"))["books"]

ids = {t["id"] for t in tr}
books = [b for b in books if not (b.get("source") == "自译" and b["id"] not in ids)]

have = {b["id"]: i for i, b in enumerate(books)}
added = 0
for t in tr:
    p = ROOT / t["file"]
    text = p.read_text(encoding="utf-8", errors="ignore") if p.exists() else ""
    parts = [{"label": "译文", "file": t["file"], "file_hant": t["file_hant"], "chars": len(text)}]
    if t.get("orig") and (ROOT / t["orig"]).exists():
        o = (ROOT / t["orig"]).read_text(encoding="utf-8", errors="ignore")
        parts.append({"label": "原文", "file": t["orig"], "file_hant": t["orig"], "chars": len(o)})
    entry = {
        "id": t["id"],
        "title": t["title"],
        "author": t["author"],
        "chars": len(text),
        "cat": t["cat"],
        "source": "自译",
        "file": t["file"],
        "file_hant": t["file_hant"],
        "parts": parts,
        "note": t.get("note", ""),
        "orig_title": t.get("orig_title", ""),
    }
    if t["id"] in have:
        books[have[t["id"]]] = entry
        continue
    books.append(entry)
    added += 1

books.sort(key=lambda b: -b["chars"])
BOOKS.write_text(json.dumps(books, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"并入译作 {added} 部，书目共 {len(books)} 部")
