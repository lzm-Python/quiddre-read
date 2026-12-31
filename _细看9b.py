import re
from pathlib import Path

def dump(i, a, b):
    t = (Path("_cut9") / ("%d.txt" % i)).read_text(encoding="utf-8")
    print("#####", i, len(t))
    print(t[a:b])

dump(910, 3000, 3900)
dump(470, 0, 1200)
dump(60097, 0, 1400)
dump(76323, 0, 1300)
