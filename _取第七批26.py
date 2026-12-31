# -*- coding: utf-8 -*-
import re, urllib.request, json
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
EN = ROOT / "英文"

BOOKS = [
    ("864", "The Master of Ballantrae", "Robert Louis Stevenson"),
    ("380", "Weir of Hermiston", "Robert Louis Stevenson"),
    ("589", "Catriona", "Robert Louis Stevenson"),
    ("848", "The Black Arrow", "Robert Louis Stevenson"),
    ("903", "The White Company", "Arthur Conan Doyle"),
    ("2845", "Sir Nigel", "Arthur Conan Doyle"),
    ("139", "The Lost World", "Arthur Conan Doyle"),
    ("2350", "His Last Bow", "Arthur Conan Doyle"),
    ("3289", "The Valley of Fear", "Arthur Conan Doyle"),
    ("8157", "Esther Waters", "George Moore"),
    ("4313", "The Odd Women", "George Gissing"),
    ("4301", "The Nether World", "George Gissing"),
    ("4526", "Born in Exile", "George Gissing"),
    ("1840", "The Financier", "Theodore Dreiser"),
    ("3629", "The Titan", "Theodore Dreiser"),
    ("28988", "Jennie Gerhardt", "Theodore Dreiser"),
    ("7048", "Triumph of the Egg, and Other Stories", "Sherwood Anderson"),
    ("32233", "The Wind Among the Reeds", "W. B. Yeats"),
    ("32491", "The Wild Swans at Coole", "W. B. Yeats"),
    ("10459", "The Celtic Twilight", "W. B. Yeats"),
    ("50155", "Cathay", "Ezra Pound"),
    ("55564", "Lustra of Ezra Pound", "Ezra Pound"),
    ("35505", "Anna of the Five Towns", "Arnold Bennett"),
    ("5247", "The Old Wives' Tale", "Arnold Bennett"),
    ("4397", "The Forsyte Saga", "John Galsworthy"),
    ("2084", "The Way of All Flesh", "Samuel Butler"),
]

for gid, _t, _a in BOOKS:
    dst = EN / ("%s.txt" % gid)
    if dst.exists():
        print(gid, "已存在", dst.stat().st_size); continue
    url = "https://www.gutenberg.org/cache/epub/%s/pg%s.txt" % (gid, gid)
    try:
        raw = urllib.request.urlopen(url, timeout=180).read().decode("utf-8", "replace")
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
    print("== %-6s %-34s %7d | %s" % (gid, _t[:34], len(re.sub(r"\s", "", body)), " / ".join(lines[:8])[:150]))
    print("    T: %s" % lines[-1][:90])

json.dump([[g, t, a] for g, t, a in BOOKS], open(ROOT / "_新抓7.json", "w", encoding="utf-8"), ensure_ascii=False)
