import re
from pathlib import Path

def show(i, pat, n=4, w=180):
    t = (Path("_cut9") / ("%d.txt" % i)).read_text(encoding="utf-8")
    ms = [m.start() for m in re.finditer(pat, t)]
    print("##", i, pat, "hits", len(ms))
    for k in ms[:n]:
        print("   ", k, repr(t[max(0,k-80):k+w]))

show(910, r'THE TRAIL OF THE MEAT')
show(470, r'INTRODUCTORY REMARKS|CONTENTS')
show(60097, r'CONTENTS|BROTHER|THE DUMB MAN|I\'M A FOOL')
show(76323, r'Transcriber|the publisher')
show(65688, r'(?m)^ - "|The following|omniscience')
