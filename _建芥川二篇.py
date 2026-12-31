# -*- coding: utf-8 -*-
import json, shutil
from pathlib import Path
from opencc import OpenCC

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
cc = OpenCC("s2tw")

ITEMS = [
    dict(raw="蜘蛛之丝", ja="蜘蛛の糸", jafile="_蜘蛛の糸", year="1918",
         head="（1918 年 · 据日文原文自译 · 全文三节）", hant_head="（1918 年 · 據日文原文自譯 · 全文三節）",
         bid="tr-kumo",
         note="1918 年发表于《赤鸟》。作者 1927 年卒，作品早已进入公有领域。全三节。"),
    dict(raw="竹丛中", ja="藪の中", jafile="_藪の中", year="1922",
         head="（1921 年 12 月脱稿，1922 年 1 月发表 · 据日文原文自译 · 全文七节）",
         hant_head="（1921 年 12 月脫稿，1922 年 1 月發表 · 據日文原文自譯 · 全文七節）",
         bid="tr-yabu",
         note="1921 年 12 月脱稿，1922 年 1 月发表于《新潮》。作者 1927 年卒，作品早已进入公有领域。全七节。"),
]

tj = ROOT / "译作.json"
d = json.loads(tj.read_text(encoding="utf-8"))
for it in ITEMS:
    raw = (ROOT / "译文" / f"_{it['raw']}.txt").read_text(encoding="utf-8").strip().split("\n")
    body = "\n".join(raw[1:]).strip()
    text = f"{it['raw']}\n\n〔日〕芥川龙之介 著　Quiddre Read 译\n\n{it['head']}\n\n{body}\n"
    (ROOT / "译文" / f"{it['raw']}.txt").write_text(text, encoding="utf-8", newline="\n")
    hant = f"{cc.convert(it['raw'])}\n\n〔日〕芥川龍之介 著　Quiddre Read 譯\n\n{it['hant_head']}\n\n{cc.convert(body)}\n"
    (ROOT / "译文" / "繁体" / f"{it['raw']}.txt").write_text(hant, encoding="utf-8", newline="\n")
    shutil.copyfile(ROOT / "原文" / "ja" / f"{it['jafile']}.txt", ROOT / "原文" / "ja" / f"{it['raw']}_ja.txt")
    d["books"] = [b for b in d["books"] if b["id"] != it["bid"]]
    d["books"].append({
        "id": it["bid"],
        "title": it["raw"],
        "author": "〔日〕芥川龙之介",
        "file": f"译文/{it['raw']}.txt",
        "file_hant": f"译文/繁体/{it['raw']}.txt",
        "orig": f"原文/ja/{it['raw']}_ja.txt",
        "orig_title": it["ja"],
        "year": it["year"],
        "cat": "译林",
        "note": it["note"],
    })
    print(it["raw"], "正文字符", len(text))
tj.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("译作条目", len(d["books"]))
