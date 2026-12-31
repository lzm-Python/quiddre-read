# -*- coding: utf-8 -*-
import json, re
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
have = {x["id"] for x in b}

BOOKS = [
 (107, "Far from the Madding Crowd", "Thomas Hardy"),
 (143, "The Mayor of Casterbridge", "Thomas Hardy"),
 (2369, "One of Ours", "Willa Cather"),
 (69730, "Death Comes for the Archbishop", "Willa Cather"),
 (1056, "Martin Eden", "Jack London"),
 (910, "White Fang", "Jack London"),
 (1164, "The Iron Heel", "Jack London"),
 (60097, "Horses and Men", "Sherwood Anderson"),
 (11696, "The Food of the Gods", "H. G. Wells"),
 (12163, "The Sleeper Awakes", "H. G. Wells"),
 (1047, "The New Machiavelli", "H. G. Wells"),
 (11640, "Love and Mr. Lewisham", "H. G. Wells"),
 (1264, "The Wheels of Chance", "H. G. Wells"),
 (76323, "Saint Joan", "George Bernard Shaw"),
 (3329, "Caesar and Cleopatra", "George Bernard Shaw"),
 (13084, "Back to Methuselah", "George Bernard Shaw"),
 (1097, "Mrs. Warren's Profession", "George Bernard Shaw"),
 (3638, "The Devil's Disciple", "George Bernard Shaw"),
 (470, "Heretics", "G. K. Chesterton"),
 (65688, "The Everlasting Man", "G. K. Chesterton"),
 (59239, "The Flying Inn", "G. K. Chesterton"),
 (557, "Puck of Pook's Hill", "Rudyard Kipling"),
 (3006, "Stalky & Co.", "Rudyard Kipling"),
 (21249, "Clayhanger", "Arnold Bennett"),
 (10658, "Hilda Lessways", "Arnold Bennett"),
 (1463, "The Private Papers of Henry Ryecroft", "George Gissing"),
 (283, "The Reef", "Edith Wharton"),
 (2948, "Where Angels Fear to Tread", "E. M. Forster"),
 (2604, "The Longest Journey", "E. M. Forster"),
 (4300, "Ulysses", "James Joyce"),
 (351, "Of Human Bondage", "W. Somerset Maugham"),
 (1906, "Erewhon", "Samuel Butler"),
]

added = []
for gid, title, author in BOOKS:
    bid = "en-%s" % gid
    if bid in have:
        print("已有", bid); continue
    rel = "英文/%s.txt" % gid
    n = len(re.sub(r"\s", "", (ROOT / rel).read_text(encoding="utf-8")))
    b.append({
        "id": bid, "title": title, "author": author, "chars": n, "cat": "英文",
        "source": "古登堡", "file": rel, "file_hant": rel,
        "parts": [{"label": "Original", "file": rel, "file_hant": rel, "chars": n}],
    })
    added.append((bid, title, n))

(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
print("新增", len(added), "总计", len(b), dict(Counter(x["cat"] for x in b)))
for a in added:
    print("  ", a)
