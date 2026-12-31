import re
from pathlib import Path

def show(i, pat, n=3, w=200):
    t = (Path("_cut9") / ("%d.txt" % i)).read_text(encoding="utf-8")
    ms = [m.start() for m in re.finditer(pat, t)]
    print("##", i, pat, "hits", len(ms))
    for k in ms[:n]:
        print("   ", k, repr(t[max(0,k-90):k+w]))

show(107, r'CHAPTER I')
show(107, r'PREFACE')
show(143, r'(?m)^I\.\s*$')
show(69730, r'PROLOGUE|THE VICAR|Chapter')
show(910, r'CHAPTER I')
show(60097, r'(?m)^[A-Z][A-Z ,\'\-]{6,}$', 5, 100)
show(11696, r'BOOK I')
show(470, r'CHAPTER I')
show(65688, r'INTRODUCTION|CHAPTER I')
show(59239, r'CHAPTER I')
show(557, r"WELAND|Weland")
show(21249, r'BOOK|CHAPTER')
