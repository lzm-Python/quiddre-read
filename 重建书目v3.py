# -*- coding: utf-8 -*-
"""重建书目 v3：合并 古登堡 + 殆知阁，输出 书目.json
字段：id / title / author / chars / file / file_hant / source / cat
"""
import json, re, hashlib
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
OLD = ROOT / "书目.json"
OUT = ROOT / "书目.json"

def norm(t):
    t = re.sub(r"[\s·・,，。：:；;、（）()《》〈〉「」『』\[\]—\-－_1-9０-９]", "", t)
    return t

def clean_title(name):
    t = Path(name).stem
    t = re.sub(r"[（(][^）)]*[）)]", "", t).strip()
    return t

def clean_author(line, title):
    s = re.sub(r"[《》〈〉「」]", "", line)
    s = re.sub(r"[（(][^）)]*[）)]", "", s)
    s = re.sub(r"[\[［][^\]］]*[\]］]", "", s)
    s = s.replace(title, "").strip()
    s = re.sub(r"^作者[:：]\s*", "", s)
    s = re.sub(r"(着|著|撰|編輯|编辑|編|编|辑|輯|校注|点校|點校)$", "", s).strip()
    s = re.sub(r"\s+", " ", s).replace(" ", "")
    s = s.strip(" 　·・,，。").replace("·", "").replace("・", "").replace(".", "")
    if s and (s in title or (len(s) > 2 and s.replace(" ", "") in title)): return ""
    if re.fullmatch(r"[序跋凡例目錄目录引一二三四五六七八九十0-9]{1,3}", s or "x"): return ""
    if "：" in s or ":" in s or "曰" in s or s.endswith("序") or len(s) > 6 or re.fullmatch(r"[A-Za-z0-9 .'\-]+", s or "-"):
        return ""
    return s

books = []
old = json.loads(OLD.read_text(encoding="utf-8")) if OLD.exists() else []
oldcat = {str(b["id"]): b.get("cat") for b in old}
oldbyid = {str(b["id"]): b for b in old}

# ---- 古登堡 ----
g = ROOT / "中文" / "古登堡"
gs = ROOT / "中文" / "古登堡简体"
for p in sorted(g.glob("*.txt")):
    if not re.fullmatch(r"\d+", p.stem):
        continue  # 跳过 {id}_{title} 重复副本
    sid = p.stem
    o = oldbyid.get(sid, {})
    simp = gs / p.name
    books.append({
        "id": sid,
        "title": o.get("title", sid),
        "author": o.get("author", ""),
        "chars": simp.stat().st_size and len(simp.read_text(encoding="utf-8", errors="ignore")) or 0,
        "file": f"中文/古登堡简体/{p.name}",
        "file_hant": f"中文/古登堡/{p.name}",
        "source": "古登堡",
        "cat": o.get("cat", ""),
    })

# ---- 殆知阁 ----
d = ROOT / "中文" / "殆知阁"
ds = ROOT / "中文" / "殆知阁简体"
seen = {norm(b["title"]) for b in books}
VER = re.compile(r"(万历本|萬曆本|程甲本|程乙本|百回本|百二十回本|全本|足本|原版|新编|新編|校注本|详注|詳註|汇评本|匯評本|词话本|詞話本)$")
def dup(t):
    k = norm(t)
    if k in seen:
        return True
    return VER.sub("", k) in seen
for p in sorted(d.glob("*.txt")):
    simp = ds / p.name
    if not simp.exists():
        continue
    title = clean_title(p.name)
    if norm(title) in seen or dup(title):
        continue
    seen.add(norm(title))
    head = p.read_text(encoding="utf-8", errors="ignore")[:800].split("\n")
    author = ""
    for line in head[:6]:
        line = line.strip()
        if not line:
            continue
        a = clean_author(line, title)
        if a:
            author = a
            break
    if not author:
        m = re.search(r"作者[:：]\s*(\S{1,12})", "\n".join(head))
        author = m.group(1) if m else ""
    text = simp.read_text(encoding="utf-8", errors="ignore")
    books.append({
        "id": "dz" + hashlib.sha1(p.name.encode("utf-8")).hexdigest()[:8],
        "title": title,
        "author": author,
        "chars": len(text),
        "file": f"中文/殆知阁简体/{p.name}",
        "file_hant": f"中文/殆知阁/{p.name}",
        "source": "殆知阁",
        "cat": "小说",
    })

books.sort(key=lambda b: (-b["chars"]))
OUT.write_text(json.dumps(books, ensure_ascii=False, indent=1), encoding="utf-8")
print("书目", len(books), "部")
print("来源:", Counter(b["source"] for b in books))
print("分类:", Counter(b["cat"] or "未分类" for b in books))
print("总字数: %.1f 万" % (sum(b["chars"] for b in books) / 10000))






