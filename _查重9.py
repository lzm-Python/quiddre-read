import json, urllib.request, urllib.parse, re
from pathlib import Path

b = json.loads(Path("书目.json").read_text(encoding="utf-8"))
en = {int(x["id"][3:]): x["title"] for x in b if x["cat"] == "英文"}
cands = [110,107,122,143,153,145,768,5267,4517,4300,2814,351,1906,470,557,3006,
         21249,10658,1463,283,2948,2604,2369,69730,1056,910,1164,60097,59239,65688,
         3329,13084,1097,3638,76323,1047,11640,11696,12163,1264]
for c in cands:
    print(c, ("INLIB: " + en[c]) if c in en else "-")

print("--- Antonia ---")
q = urllib.parse.quote("Antonia Cather")
html = urllib.request.urlopen("https://www.gutenberg.org/ebooks/search/?query=" + q, timeout=30).read().decode("utf-8", "ignore")
pat = r'/ebooks/(\d+)"[^>]*>.*?class="title">(.*?)</span>.*?class="subtitle">(.*?)</span>'
for i, t, a in re.findall(pat, html, re.S)[:6]:
    print(i, re.sub(r"<[^>]+>", "", t).strip(), "|", re.sub(r"<[^>]+>", "", a).strip())

print("--- Sandburg ---")
q = urllib.parse.quote("Carl Sandburg")
html = urllib.request.urlopen("https://www.gutenberg.org/ebooks/search/?query=" + q, timeout=30).read().decode("utf-8", "ignore")
for i, t, a in re.findall(pat, html, re.S)[:8]:
    print(i, re.sub(r"<[^>]+>", "", t).strip(), "|", re.sub(r"<[^>]+>", "", a).strip())
