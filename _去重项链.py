# -*- coding: utf-8 -*-
import json
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
b = [x for x in b if x["id"] != "tr-parure"]
(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")

t = json.loads((ROOT / "译作.json").read_text(encoding="utf-8"))
t["books"] = [x for x in t["books"] if x["id"] != "tr-parure"]
(ROOT / "译作.json").write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding="utf-8")

for p in ["译文/项链.txt", "译文/繁体/项链.txt", "原文/fr/项链_fr.txt", "译文/_项链.txt"]:
    f = ROOT / p
    if f.exists():
        f.unlink()
        print("删", p)
from collections import Counter
print("书目", len(b), Counter(x["cat"] for x in b)["译林"], "译作", len(t["books"]))
