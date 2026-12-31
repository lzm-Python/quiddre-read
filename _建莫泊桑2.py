# -*- coding: utf-8 -*-
import json, shutil
from pathlib import Path
from opencc import OpenCC

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
cc = OpenCC("s2tw")

ITEMS = [
    dict(raw="项链", fr="La Parure", year="1884",
         head="（1884 年 · 据法文原文自译 · 全文）", hant_head="（1884 年 · 據法文原文自譯 · 全文）",
         bid="tr-parure",
         note="1884 年 2 月 17 日发表于《高卢人报》。作者 1893 年卒，作品早已进入公有领域。"),
    dict(raw="我的叔叔于勒", fr="Mon oncle Jules", year="1883",
         head="（1883 年 · 据法文原文自译 · 全文）", hant_head="（1883 年 · 據法文原文自譯 · 全文）",
         bid="tr-onclejules",
         note="1883 年 8 月 7 日发表于《高卢人报》。作者 1893 年卒，作品早已进入公有领域。"),
]

tj = ROOT / "译作.json"
d = json.loads(tj.read_text(encoding="utf-8"))
for it in ITEMS:
    raw = (ROOT / "译文" / f"_{it['raw']}.txt").read_text(encoding="utf-8").strip().split("\n")
    body = "\n".join(raw[1:]).strip().lstrip("　 ")
    text = f"{it['raw']}\n\n〔法〕居伊·德·莫泊桑 著　Quiddre Read 译\n\n{it['head']}\n\n{body}\n"
    (ROOT / "译文" / f"{it['raw']}.txt").write_text(text, encoding="utf-8", newline="\n")
    hant = f"{cc.convert(it['raw'])}\n\n〔法〕居伊·德·莫泊桑 著　Quiddre Read 譯\n\n{it['hant_head']}\n\n{cc.convert(body)}\n"
    (ROOT / "译文" / "繁体" / f"{it['raw']}.txt").write_text(hant, encoding="utf-8", newline="\n")
    shutil.copyfile(ROOT / "原文" / "fr" / f"_{it['raw']}.txt", ROOT / "原文" / "fr" / f"{it['raw']}_fr.txt")
    d["books"] = [b for b in d["books"] if b["id"] != it["bid"]]
    d["books"].append({
        "id": it["bid"],
        "title": it["raw"],
        "author": "〔法〕居伊·德·莫泊桑",
        "file": f"译文/{it['raw']}.txt",
        "file_hant": f"译文/繁体/{it['raw']}.txt",
        "orig": f"原文/fr/{it['raw']}_fr.txt",
        "orig_title": it["fr"],
        "year": it["year"],
        "cat": "译林",
        "note": it["note"],
    })
    print(it["raw"], "正文字符", len(text))
tj.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
print("译作条目", len(d["books"]))
