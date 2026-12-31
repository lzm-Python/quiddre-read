import re
from pathlib import Path

IDS = [107,143,2369,69730,1056,910,1164,60097,11696,12163,1047,11640,1264,
       76323,3329,13084,1097,3638,470,65688,59239,557,3006,21249,10658,1463,
       283,2948,2604,4300,351,1906]

for i in IDS:
    p = Path("英文") / ("%d.txt" % i)
    t = p.read_text(encoding="utf-8")
    t = t.replace("_", "")
    t = re.sub(r'\[Illustration[^\]]*\]\n*', '', t, flags=re.S)
    t = re.sub(r'(?m)^[ \t]*[*=\-–—~#·\.\s]{4,}[ \t]*$\n?', '', t)
    t = re.sub(r'(?m)^[ \t]+$', '', t)
    t = re.sub(r'[ ]{2,}', ' ', t)
    t = re.sub(r'\n{3,}', '\n\n', t).strip("\n") + "\n"
    p.write_text(t, encoding="utf-8", newline="\n")
    print(i, len(re.sub(r'\s', '', t)), "us", t.count("_"), "|", t[:70].replace("\n", " / "), "||", t[-70:].replace("\n", " / "))
