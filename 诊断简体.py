from pathlib import Path
from collections import Counter
import opencc

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
D = ROOT / "中文" / "古登堡简体"
cc = opencc.OpenCC("t2s")

cnt = Counter()
files = 0
bad = []
for p in D.glob("*.txt"):
    t = p.read_text(encoding="utf-8", errors="ignore")
    files += 1
    # 简体字“变形”检查：把每个字单独过 t2s，仍变化的说明是繁体字
    hit = 0
    for ch in set(t):
        if "\u4e00" <= ch <= "\u9fff" and cc.convert(ch) != ch:
            n = t.count(ch)
            cnt[ch] += n
            hit += n
    if hit:
        bad.append((hit, p.name))

print("扫描文件", files)
print("残留繁体字总数", sum(cnt.values()))
print("top40:", cnt.most_common(40))
bad.sort(reverse=True)
print("最脏10个:", bad[:10])
