import csv, json, re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
HAN = ROOT / "中文" / "古登堡"
SIM = ROOT / "中文" / "古登堡简体"
CAT = Path(r"C:\Users\Administrator\AppData\Local\Temp\pgcat\pg.csv")

meta = {}
with open(CAT, encoding="utf-8", newline="") as fh:
    for r in csv.DictReader(fh):
        if re.search("zh", r["Language"]) and r["Type"] == "Text":
            meta[r["Text#"]] = r

books = []
for p in sorted(SIM.glob("*.txt")):
    if not re.fullmatch(r"\d+\.txt", p.name):
        continue
    bid = p.stem
    han = HAN / p.name
    if not han.exists():
        continue
    chars = len(p.read_text(encoding="utf-8", errors="ignore"))
    if chars < 500:
        continue
    m = meta.get(bid, {})
    title = (m.get("Title") or f"未命名 {bid}").strip()
    books.append({
        "id": int(bid),
        "title": title,
        "author": (m.get("Authors") or "").strip(),
        "chars": chars,
        "file": f"中文/古登堡简体/{bid}.txt",
        "file_hant": f"中文/古登堡/{bid}.txt",
        "source": f"https://www.gutenberg.org/ebooks/{bid}",
    })

books.sort(key=lambda x: x["id"])
(ROOT / "书目.json").write_text(
    json.dumps(books, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

total = sum(b["chars"] for b in books)
print(f"书目 {len(books)} 部，合计 {total/10000:.0f} 万字")
print("简体最大:", max(books, key=lambda x: x["chars"])["title"])
