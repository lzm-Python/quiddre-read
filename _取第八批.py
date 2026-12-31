import urllib.request, time, os
from pathlib import Path

IDS = [159,1013,718,7308,6424,524,39162,1695,5265,1718,1720,1696,20058,130,
       3825,3328,3790,4023,3618,3543,1188,3781,3095,2520,1685,
       75181,75182,70875,72609,61085,1321,284,1240,2908]

raw = Path("_raw8"); raw.mkdir(exist_ok=True)
for i in IDS:
    p = raw / ("%d.txt" % i)
    if p.exists() and p.stat().st_size > 5000:
        print(i, "cached", p.stat().st_size); continue
    url = "https://www.gutenberg.org/cache/epub/%d/pg%d.txt" % (i, i)
    for k in range(3):
        try:
            d = urllib.request.urlopen(url, timeout=60).read()
            p.write_bytes(d)
            print(i, "ok", len(d)); break
        except Exception as e:
            print(i, "err", e); time.sleep(3)
    time.sleep(0.6)
