import csv, json, os, re, sys
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
DIR = ROOT / "中文" / "古登堡"
CAT = Path(r"C:\Users\Administrator\AppData\Local\Temp\pgcat\pg.csv")

# 1. 按 id 归并，保留最大的一份，统一命名为 {id}.txt
groups = {}
for p in DIR.glob("*.txt"):
    m = re.match(r"^(\d+)", p.name)
    if not m:
        continue
    groups.setdefault(m.group(1), []).append(p)

removed = kept = 0
for bid, files in groups.items():
    files.sort(key=lambda x: x.stat().st_size, reverse=True)
    best = files[0]
    if best.stat().st_size < 200:
        for f in files:
            f.unlink(missing_ok=True)
        removed += len(files)
        continue
    target = DIR / f"{bid}.txt"
    if best.resolve() != target.resolve():
        os.replace(best, target)
    for f in files[1:]:
        if f.exists() and f.resolve() != target.resolve():
            f.unlink()
            removed += 1
    kept += 1

print(f"保留 {kept} 部，清理 {removed} 个重复/空文件")

# 2. 读目录元数据
meta = {}
with open(CAT, encoding="utf-8", newline="") as fh:
    for r in csv.DictReader(fh):
        if re.search("zh", r["Language"]) and r["Type"] == "Text":
            meta[r["Text#"]] = r

# 3. 生成书目
books = []
for bid, files in groups.items():
    t = DIR / f"{bid}.txt"
    if not t.exists():
        continue
    m = meta.get(bid, {})
    text = t.read_text(encoding="utf-8", errors="ignore")
    chars = len(text)
    if chars < 500:
        continue
    books.append({
        "id": int(bid),
        "title": (m.get("Title") or f"未命名 {bid}").strip(),
        "author": (m.get("Authors") or "").strip(),
        "chars": chars,
        "file": f"中文/古登堡/{bid}.txt",
        "source": f"https://www.gutenberg.org/ebooks/{bid}",
    })

books.sort(key=lambda x: x["id"])
out = ROOT / "书目.json"
out.write_text(json.dumps(books, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

total = sum(b["chars"] for b in books)
print(f"书目 {len(books)} 部，合计 {total/10000:.0f} 万字")
print(f"最大: {max(books, key=lambda x: x['chars'])['title']} {max(b['chars'] for b in books)/10000:.1f} 万字")
