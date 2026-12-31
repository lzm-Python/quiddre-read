from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
F = ROOT / "中文" / "古登堡"
for name in ["24111.txt", "54567.txt", "27204.txt", "12479.txt"]:
    raw = (F / name).read_bytes()
    print("=== ", name, len(raw))
    for enc in ("utf-8", "gb18030", "big5", "utf-16", "utf-8-sig"):
        try:
            t = raw.decode(enc, errors="ignore")
        except Exception as e:
            print(enc, "fail", e); continue
        cjk = sum(1 for c in t if "\u4e00" <= c <= "\u9fff")
        print(f"  {enc:10s} 长度{len(t):8d} 汉字{cjk:8d} 占比{cjk/max(len(t),1)*100:5.1f}%  片段{t[2000:2040]!r}")
