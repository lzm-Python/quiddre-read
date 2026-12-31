import urllib.request, time, re
from pathlib import Path

IDS = [107,143,2369,69730,1056,910,1164,60097,11696,12163,1047,11640,1264,
       76323,3329,13084,1097,3638,470,65688,59239,557,3006,21249,10658,1463,
       283,2948,2604,4300,351,1906]

raw = Path("_raw9"); raw.mkdir(exist_ok=True)
for i in IDS:
    p = raw / ("%d.txt" % i)
    if p.exists() and p.stat().st_size > 5000:
        print(i, "cached", p.stat().st_size); continue
    url = "https://www.gutenberg.org/cache/epub/%d/pg%d.txt" % (i, i)
    for k in range(3):
        try:
            d = urllib.request.urlopen(url, timeout=60).read()
            p.write_bytes(d); print(i, "ok", len(d)); break
        except Exception as e:
            print(i, "err", e); time.sleep(3)
    time.sleep(0.6)
