# -*- coding: utf-8 -*-
import re, urllib.request, json
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
EN = ROOT / "英文"

BOOKS = [
    ("416", "Winesburg, Ohio", "Sherwood Anderson"),
    ("24", "O Pioneers!", "Willa Cather"),
    ("217", "Sons and Lovers", "D. H. Lawrence"),
    ("28948", "The Rainbow", "D. H. Lawrence"),
    ("4240", "Women in Love", "D. H. Lawrence"),
    ("2891", "Howards End", "E. M. Forster"),
    ("2641", "A Room with a View", "E. M. Forster"),
    ("61221", "A Passage to India", "E. M. Forster"),
    ("4217", "A Portrait of the Artist as a Young Man", "James Joyce"),
    ("2775", "The Good Soldier", "Ford Madox Ford"),
    ("543", "Main Street", "Sinclair Lewis"),
    ("1156", "Babbitt", "Sinclair Lewis"),
    ("9830", "The Beautiful and Damned", "F. Scott Fitzgerald"),
    ("805", "This Side of Paradise", "F. Scott Fitzgerald"),
    ("11052", "The Custom of the Country", "Edith Wharton"),
    ("3026", "North of Boston", "Robert Frost"),
    ("109", "Renascence, and Other Poems", "Edna St. Vincent Millay"),
    ("1709", "New Grub Street", "George Gissing"),
    ("482", "The Woodlanders", "Thomas Hardy"),
    ("1438", "No Name", "Wilkie Collins"),
    ("7381", "The Eustace Diamonds", "Anthony Trollope"),
    ("18000", "Phineas Finn", "Anthony Trollope"),
    ("2870", "Washington Square", "Henry James"),
    ("624", "Looking Backward, 2000-1887", "Edward Bellamy"),
    ("140", "The Jungle", "Upton Sinclair"),
]

for gid, _t, _a in BOOKS:
    dst = EN / ("%s.txt" % gid)
    if dst.exists():
        print(gid, "已存在", dst.stat().st_size); continue
    url = "https://www.gutenberg.org/cache/epub/%s/pg%s.txt" % (gid, gid)
    try:
        raw = urllib.request.urlopen(url, timeout=120).read().decode("utf-8", "replace")
    except Exception as ex:
        print(gid, "FAIL", ex); continue
    raw = raw.replace("\r\n", "\n").replace("\r", "\n")
    m = re.search(r"\*\*\* ?START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*", raw)
    body = raw[m.end():] if m else raw
    cut = len(body)
    for pat in [r"\*\*\* ?END OF (?:THE|THIS) PROJECT GUTENBERG",
                r"End of (?:the )?Project Gutenberg",
                r"End of Project Gutenberg's"]:
        mm = re.search(pat, body)
        if mm:
            cut = min(cut, mm.start())
    body = body[:cut].strip("\n ") + "\n"
    dst.write_text(body, encoding="utf-8", newline="\n")
    print(gid, len(re.sub(r"\s", "", body)))

json.dump([[g, t, a] for g, t, a in BOOKS], open(ROOT / "_新抓5.json", "w", encoding="utf-8"), ensure_ascii=False)
