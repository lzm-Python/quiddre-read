# -*- coding: utf-8 -*-
import re, urllib.request, json
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
EN = ROOT / "英文"

BOOKS = [
    ("2021", "Nostromo: A Tale of the Seaboard", "Joseph Conrad"),
    ("974", "The Secret Agent", "Joseph Conrad"),
    ("2480", "Under Western Eyes", "Joseph Conrad"),
    ("1142", "Typhoon", "Joseph Conrad"),
    ("17731", "The Nigger of the Narcissus", "Joseph Conrad"),
    ("6378", "Victory: An Island Tale", "Joseph Conrad"),
    ("2186", "Captains Courageous", "Rudyard Kipling"),
    ("2781", "Just So Stories", "Rudyard Kipling"),
    ("1858", "Plain Tales from the Hills", "Rudyard Kipling"),
    ("1937", "The Second Jungle Book", "Rudyard Kipling"),
    ("3045", "The Last Chronicle of Barset", "Anthony Trollope"),
    ("2158", "The Prime Minister", "Anthony Trollope"),
    ("3166", "Doctor Thorne", "Anthony Trollope"),
    ("19500", "Can You Forgive Her?", "Anthony Trollope"),
    ("3622", "The Duke's Children", "Anthony Trollope"),
    ("7849", "The Trial", "Franz Kafka"),
    ("66073", "Death in Venice", "Thomas Mann"),
    ("2500", "Siddhartha", "Hermann Hesse"),
    ("29345", "Mountain Interval", "Robert Frost"),
    ("4399", "A Few Figs from Thistles", "Edna St. Vincent Millay"),
    ("1459", "Prufrock and Other Observations", "T. S. Eliot"),
    ("1280", "Spoon River Anthology", "Edgar Lee Masters"),
    ("28665", "Sea Garden", "H. D."),
]

for gid, _t, _a in BOOKS:
    dst = EN / ("%s.txt" % gid)
    if dst.exists():
        print(gid, "已存在", dst.stat().st_size); continue
    url = "https://www.gutenberg.org/cache/epub/%s/pg%s.txt" % (gid, gid)
    try:
        raw = urllib.request.urlopen(url, timeout=150).read().decode("utf-8", "replace")
    except Exception as ex:
        print(gid, "FAIL", ex); continue
    raw = raw.replace("\r\n", "\n").replace("\r", "\n")
    m = re.search(r"\*\*\* ?START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*", raw)
    body = raw[m.end():] if m else raw
    cut = len(body)
    mm = re.search(r"\*\*\* ?END OF (?:THE|THIS) PROJECT GUTENBERG", body)
    if mm:
        cut = mm.start()
    body = body[:cut].strip("\n ") + "\n"
    dst.write_text(body, encoding="utf-8", newline="\n")
    lines = [x.strip() for x in body.split("\n") if x.strip()]
    print("== %s %-36s %7d | %s" % (gid, _t[:36], len(re.sub(r"\s", "", body)), " / ".join(lines[:6])[:130]))
    print("    TAIL: %s" % " | ".join(lines[-2:])[:110])

json.dump([[g, t, a] for g, t, a in BOOKS], open(ROOT / "_新抓6.json", "w", encoding="utf-8"), ensure_ascii=False)
