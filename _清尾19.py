# -*- coding: utf-8 -*-
import json, re
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
got = json.loads((ROOT / "_新抓18.json").read_text(encoding="utf-8"))

TAIL = {
    "26": ["Transcriber’s Notes"],
    "47935": ["End of Project Gutenberg's Fathers and Sons"],
    "1237": ["The Secrets of a Princess"],
    "44747": ["CHAPTER LXX TRANQUILITY"],
    "154": ["End of Project Gutenberg's The Rise of Silas Lapham"],
    "76513": ["Replaced question mark with period"],
    "4276": ["THE WALTER SCOTT PRESS"],
    "394": ["PRINTED BY TURNBULL AND SPEARS"],
    "2413": ["End of Project Gutenberg's Madame Bovary"],
    "6593": ["End of Project Gutenberg's The History of Tom Jones"],
}

for gid, keys in TAIL.items():
    p = ROOT / "英文" / ("%s.txt" % gid)
    t = p.read_text(encoding="utf-8")
    cut = None
    for k in keys:
        i = t.find(k)
        if i > 0:
            cut = i if cut is None else min(cut, i)
    if cut:
        t = t[:cut].rstrip(" *\n\t·-—") + "\n"
        p.write_text(t, encoding="utf-8", newline='\n')
        print("%6s 截尾 @%d -> %8d | %s" % (gid, cut, len(re.sub(r'\s', '', t)), t[-90:].replace("\n", " / ")))
    else:
        print("%6s 未命中尾部标记" % gid)

b = json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))
idx = {x["id"]: x for x in b}
for gid, title, author, _c in got:
    x = idx["en-%s" % gid]
    n = len(re.sub(r"\s", "", (ROOT / "英文" / ("%s.txt" % gid)).read_text(encoding="utf-8")))
    x["chars"] = n
    x["parts"][0]["chars"] = n
(ROOT / "书目.json").write_text(json.dumps(b, ensure_ascii=False, indent=1), encoding="utf-8")
print("书目", len(b))
