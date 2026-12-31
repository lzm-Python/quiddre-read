# -*- coding: utf-8 -*-
"""把同一部书的多卷／多版本合并成一条书目
输入 书目.json（一册一条），输出 书目.json（一书一条，parts 里放各卷）
"""
import json, re
from pathlib import Path
from collections import defaultdict, Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
SRC = ROOT / "书目_展开.json"
OUT = ROOT / "书目.json"

books = json.loads(SRC.read_text(encoding="utf-8"))

VOL = re.compile(r"(?:—|–|-)?\s*(?:Volume|Vol\.?|Part|卷)\s*([0-9IVXLC]{1,4}(?:\s*(?:and|&|–|-|~|to)\s*[0-9IVXLC]{1,4})?)\s*(?:[:：].*)?$", re.I)

def base_title(t):
    s = re.sub(r"\s*[—–-]\s*(?:Volume|Part|Vol\.?)\s*[0-9IVXLC]+\s*[:：].*$", "", t, flags=re.I)
    s = re.sub(r",?\s*(?:Volume|Vol\.?|Part)\s*[0-9IVXLC]+.*$", "", s, flags=re.I)
    s = re.sub(r",?\s*(?:Complete|Selections?|Unabridged)\b.*$", "", s, flags=re.I)
    s = re.sub(r"[（(][^）)]*[）)]", "", s)
    s = re.sub(r"\s+[—–-]\s*$", "", s)
    return s.strip() or t.strip()

def key(t):
    return re.sub(r"[\s·・,，。：:；;、]", "", base_title(t))

def vol_start(t):
    m = VOL.search(t)
    if not m:
        return -1
    nums = re.findall(r"[0-9]{1,3}", m.group(1))
    if nums:
        return int(nums[0])
    roman = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    first = re.sub(r"[^IVXLC]", "", m.group(1).upper())
    n = 0
    for i, ch in enumerate(first):
        val = roman.get(ch, 0)
        nxt = roman.get(first[i + 1:i + 2], 0)
        n += -val if val < nxt else val
    return n or -1

def vol_label(t):
    m = VOL.search(t)
    if m:
        v = m.group(1).replace(" ", "").replace("and", "–").replace("&", "–")
        return "卷 " + v
    if re.search(r"Complete|Selections?", t, re.I):
        return "全本"
    return "全本"

groups = defaultdict(list)
for b in books:
    groups[key(b["title"])].append(b)

out = []
merged_groups = 0
dropped = 0
for k, items in groups.items():
    title = base_title(items[0]["title"])
    # 完全同名的跨来源重复，只留最长的一份
    uniq = {}
    for b in items:
        n = re.sub(r"\s+", "", b["title"])
        if n not in uniq or b["chars"] > uniq[n]["chars"]:
            uniq[n] = b
    kept = list(uniq.values())
    dropped += len(items) - len(kept)
    kept.sort(key=lambda b: (vol_start(b["title"]), -b["chars"]))
    # 有「全本」且篇幅够大 → 只留全本，避免同时出现全本与分卷
    whole = [b for b in kept if vol_start(b["title"]) < 0]
    if whole and len(kept) > 1:
        best = max(whole, key=lambda b: b["chars"])
        if best["chars"] >= 0.45 * sum(b["chars"] for b in kept):
            dropped += len(kept) - 1
            kept = [best]

    # 分卷能首尾相接铺满全书时，去掉「全本」与被包含的子卷
    def rng(b):
        m = VOL.search(b["title"])
        if not m:
            return None
        nums = re.findall(r"[0-9]{1,3}", m.group(1))
        if not nums:
            return None
        a = int(nums[0])
        return (a, int(nums[1]) if len(nums) > 1 else a)

    ranges = [(rng(b), b) for b in kept]
    rs = sorted([r for r, _ in ranges if r])
    if rs:
        end_max = max(r[1] for r in rs)
        covered, gaps = set(), False
        for a, e in rs:
            covered |= set(range(a, e + 1))
        gaps = any(i not in covered for i in range(1, end_max + 1))
        if not gaps:
            new_kept = []
            for r, b in ranges:
                if r is None:
                    dropped += 1          # 全本，且有完整分卷
                    continue
                if any(r != r2 and r2[0] <= r[0] and r2[1] >= r[1] for r2, _ in ranges if r2):
                    dropped += 1          # 被更大的卷次覆盖
                    continue
                new_kept.append(b)
            if new_kept:
                kept = new_kept
    if len(kept) > 1:
        merged_groups += 1
    parts = []
    for b in kept:
        lab = vol_label(b["title"]) if len(kept) > 1 else "全本"
        parts.append({"label": lab, "file": b["file"], "file_hant": b["file_hant"], "chars": b["chars"]})
    # 同一 label 出现多次时加序号
    seen = Counter()
    for p in parts:
        seen[p["label"]] += 1
        if seen[p["label"]] > 1:
            p["label"] = f"{p['label']} ({seen[p['label']]})"
    author = next((b["author"] for b in kept if b.get("author")), "")
    cat = Counter(b["cat"] for b in kept).most_common(1)[0][0]
    out.append({
        "id": kept[0]["id"],
        "title": title,
        "author": author,
        "chars": sum(p["chars"] for p in parts),
        "cat": cat,
        "source": kept[0]["source"] if len({b["source"] for b in kept}) == 1 else "多源",
        "file": parts[0]["file"],
        "file_hant": parts[0]["file_hant"],
        "parts": parts,
    })

out.sort(key=lambda b: -b["chars"])
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"原 {len(books)} 条 → 合并后 {len(out)} 部（{merged_groups} 部含多卷，去掉重复 {dropped} 条）")
print("分类:", Counter(b["cat"] for b in out))
print("总字数 %.1f 万" % (sum(b["chars"] for b in out) / 10000))
