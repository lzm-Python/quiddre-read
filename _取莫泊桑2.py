# -*- coding: utf-8 -*-
import io, json, re, urllib.parse, urllib.request

BASE = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\fr\\"
PAGES = [("Mon oncle Jules", "_我的叔叔于勒"), ("La Parure", "_项链")]

for title, fn in PAGES:
    q = urllib.parse.urlencode({
        "action": "query", "prop": "extracts", "explaintext": "1",
        "format": "json", "titles": title, "redirects": "1",
    })
    url = "https://fr.wikisource.org/w/api.php?" + q
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    d = json.loads(urllib.request.urlopen(req, timeout=90).read().decode("utf-8"))
    pages = d["query"]["pages"]
    page = next(iter(pages.values()))
    txt = page.get("extract", "")
    txt = re.sub(r"\n{3,}", "\n\n", txt).strip()
    io.open(BASE + fn + ".txt", "w", encoding="utf-8", newline="\n").write(txt + "\n")
    print(title, "chars", len(txt), "paras", txt.count("\n\n") + 1)
    print("  HEAD:", txt[:200].replace("\n", " | "))
    print("  TAIL:", txt[-200:].replace("\n", " | "))
