import json
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
books = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))

low = []
for b in books:
    t = (ROOT / b["file"]).read_text(encoding="utf-8", errors="ignore")[:20000]
    cjk = sum(1 for c in t if "\u4e00" <= c <= "\u9fff")
    ratio = cjk / max(1, len(t))
    b["cjk"] = round(ratio, 3)
    if ratio < 0.15:
        low.append((b["title"][:50], ratio, b["chars"]))

print("低中文占比条目:", len(low))
for x in low[:20]:
    print(x)
