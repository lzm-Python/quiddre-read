import re, json
from pathlib import Path
from collections import Counter

IDS = [159,1013,718,7308,6424,524,39162,1695,5265,1718,1720,1696,20058,130,
       3825,3328,3790,4023,3618,3543,1188,3781,3095,2520,1685,
       75181,75182,70875,72609,61085,1321,284,1240,2908]

BAD = [r'Produced by', r'E-text prepared', r'pglaf', r'ccx074', r'pgdp', r'Proofread',
       r'Project Gutenberg', r'\[Illustration', r'\*\*\*', r'Transcriber', r'^\s*\[Frontispiece',
       r'^\s*=+', r'TABLE OF CONTENTS', r'^\s*CONTENTS\s*$', r'JTABLE', r'BOOKS BY']

for i in IDS:
    t = (Path("英文") / ("%d.txt" % i)).read_text(encoding="utf-8")
    n = len(re.sub(r'\s', '', t))
    us = t.count("_")
    hits = []
    for ln, line in enumerate(t.split("\n"), 1):
        for pat in BAD:
            if re.search(pat, line, re.I if pat.startswith(('produced','e-text','proofread','project','transcriber')) else 0):
                hits.append((ln, line.strip()[:90]))
                break
    print("="*60)
    print(i, "chars", n, "underscore", us)
    print(" first:", t[:110].replace("\n", " | "))
    print(" last :", t[-110:].replace("\n", " | "))
    for h in hits[:8]:
        print("  !", h[0], h[1])
