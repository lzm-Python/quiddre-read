import re
from pathlib import Path

IDS = [159,1013,718,7308,6424,524,39162,1695,5265,1718,1720,1696,20058,130,
       3825,3328,3790,4023,3618,3543,1188,3781,3095,2520,1685,
       75181,75182,70875,72609,61085,1321,284,1240,2908]

raw = Path("_raw8")
for i in IDS:
    t = (raw / ("%d.txt" % i)).read_text(encoding="utf-8", errors="ignore")
    s = t.find("START OF THE PROJECT GUTENBERG")
    body = t[t.find("\n", s)+1:] if s >= 0 else t
    print("="*70)
    print(i, "len", len(body))
    print("--- HEAD ---")
    print(body[:700].replace("\n", "\\n"))
    print("--- TAIL ---")
    print(body[-700:].replace("\n", "\\n"))
