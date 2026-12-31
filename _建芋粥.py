# -*- coding: utf-8 -*-
import json, shutil
from pathlib import Path
from opencc import OpenCC

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
raw = (ROOT / "译文" / "_芋粥.txt").read_text(encoding="utf-8").strip().split("\n")
body = "\n".join(raw[1:]).strip()
head = "芋粥\n\n〔日〕芥川龙之介 著　Quiddre Read 译\n\n（1916 年 · 据日文原文自译 · 全文）\n\n"
text = head + body + "\n"
(ROOT / "译文" / "芋粥.txt").write_text(text, encoding="utf-8", newline="\n")

cc = OpenCC("s2tw")
hant = head.replace("据日文原文自译", "據日文原文自譯")
(ROOT / "译文" / "繁体").mkdir(parents=True, exist_ok=True)
(ROOT / "译文" / "繁体" / "芋粥.txt").write_text(cc.convert(text), encoding="utf-8", newline="\n")

shutil.copyfile(ROOT / "原文" / "ja" / "_芋粥.txt", ROOT / "原文" / "ja" / "芋粥_ja.txt")

tj = ROOT / "译作.json"
d = json.loads(tj.read_text(encoding="utf-8"))
d["books"] = [b for b in d["books"] if b["id"] != "tr-imogayu"]
d["books"].append({
    "id": "tr-imogayu",
    "title": "芋粥",
    "author": "〔日〕芥川龙之介",
    "file": "译文/芋粥.txt",
    "file_hant": "译文/繁体/芋粥.txt",
    "orig": "原文/ja/芋粥_ja.txt",
    "orig_title": "芋粥",
    "year": "1916",
    "cat": "译林",
    "note": "1916 年 9 月发表于《新小说》，篇末自记「大正五年八月」。作者 1927 年卒，作品早已进入公有领域。"
})
tj.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("译文正文字符数：", len(text), " 译作条目：", len(d["books"]))
