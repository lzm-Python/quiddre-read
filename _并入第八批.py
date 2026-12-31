# -*- coding: utf-8 -*-
import json, re
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
have = {x["id"] for x in b}

BOOKS = [
 (159, "The Island of Doctor Moreau", "H. G. Wells"),
 (1013, "The First Men in the Moon", "H. G. Wells"),
 (718, "Tono-Bungay", "H. G. Wells"),
 (7308, "The History of Mr. Polly", "H. G. Wells"),
 (6424, "A Modern Utopia", "H. G. Wells"),
 (524, "Ann Veronica", "H. G. Wells"),
 (39162, "Kipps", "H. G. Wells"),
 (1695, "The Man Who Was Thursday", "G. K. Chesterton"),
 (5265, "The Ball and the Cross", "G. K. Chesterton"),
 (1718, "Manalive", "G. K. Chesterton"),
 (1720, "The Man Who Knew Too Much", "G. K. Chesterton"),
 (1696, "The Club of Queer Trades", "G. K. Chesterton"),
 (20058, "The Napoleon of Notting Hill", "G. K. Chesterton"),
 (130, "Orthodoxy", "G. K. Chesterton"),
 (3825, "Pygmalion", "George Bernard Shaw"),
 (3328, "Man and Superman", "George Bernard Shaw"),
 (3790, "Major Barbara", "George Bernard Shaw"),
 (4023, "Candida", "George Bernard Shaw"),
 (3618, "Arms and the Man", "George Bernard Shaw"),
 (3543, "Heartbreak House", "George Bernard Shaw"),
 (1188, "The Lair of the White Worm", "Bram Stoker"),
 (3781, "The Jewel of Seven Stars", "Bram Stoker"),
 (3095, "The Lady of the Shroud", "Bram Stoker"),
 (2520, "The Man", "Bram Stoker"),
 (1685, "The Mystery of the Yellow Room", "Gaston Leroux"),
 (70875, "Arrowsmith", "Sinclair Lewis"),
 (72609, "Elmer Gantry", "Sinclair Lewis"),
 (61085, "In Our Time", "Ernest Hemingway"),
 (1321, "The Waste Land", "T. S. Eliot"),
 (284, "The House of Mirth", "Edith Wharton"),
 (1240, "The Playboy of the Western World", "J. M. Synge"),
 (2908, "Strife", "John Galsworthy"),
]

def chars(rel):
    return len(re.sub(r"\s", "", (ROOT / rel).read_text(encoding="utf-8")))

added = []
for gid, title, author in BOOKS:
    bid = "en-%s" % gid
    if bid in have:
        print("已有", bid); continue
    rel = "英文/%s.txt" % gid
    n = chars(rel)
    b.append({
        "id": bid, "title": title, "author": author, "chars": n, "cat": "英文",
        "source": "古登堡", "file": rel, "file_hant": rel,
        "parts": [{"label": "Original", "file": rel, "file_hant": rel, "chars": n}],
    })
    added.append((bid, title, n))

# 美国悲剧两卷合为一条
if "en-75181" not in have:
    f1, f2 = "英文/75181.txt", "英文/75182.txt"
    n1, n2 = chars(f1), chars(f2)
    b.append({
        "id": "en-75181", "title": "An American Tragedy", "author": "Theodore Dreiser",
        "chars": n1 + n2, "cat": "英文", "source": "古登堡", "file": f1, "file_hant": f1,
        "parts": [
            {"label": "Volume I", "file": f1, "file_hant": f1, "chars": n1},
            {"label": "Volume II", "file": f2, "file_hant": f2, "chars": n2},
        ],
    })
    added.append(("en-75181", "An American Tragedy（两卷）", n1 + n2))

(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
print("新增", len(added), "总计", len(b), dict(Counter(x["cat"] for x in b)))
for a in added:
    print("  ", a)
