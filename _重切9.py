import re
from pathlib import Path

SRC = Path("_cut9"); DST = Path("英文")

# id: (锚点正则, 第几次, 尾部锚点, 是否去下划线, 是否按正则)
R = {
 107:  (r'CHAPTER I\nDescription of Farmer Oak', 1, "\nTranscriber’s note", False),
 143:  (r'I\.\n\nOne evening of late summer', 1, None, False),
 2369: (None, 1, None, False),
 69730:("_PROLOGUE_", 1, None, True),
 1056: (r'CHAPTER I\.\n\nThe one opened the door with a latch-key', 1, None, False),
 910:  (r'PART I\n\nCHAPTER I\nTHE TRAIL OF THE MEAT', 1, None, False),
 1164: (r'FOREWORD', 2, None, False),
 60097:(r'FOREWORD', 1, "PRINTED IN U.S.A.", False),
 11696:(r'THE DAWN OF THE FOOD\.\n\nTHE FOOD OF THE GODS\.', 1, None, True),
 12163:(None, 1, None, True),
 1047: (r'BOOK THE FIRST: THE MAKING OF A MAN', 1, None, False),
 11640:(r'CHAPTER I\.\n\nINTRODUCES MR\. LEWISHAM', 1, None, True),
 1264: (r'I\.\nTHE PRINCIPAL CHARACTER IN THE STORY', 1, None, False),
 76323:(r'PREFACE TO SAINT JOAN', 1, "\n                          Transcriber’s Notes", True),
 3329: (r'ACT I\n\n_An October night', 1, None, True),
 13084:(r'PREFACE\n\nThe Infidel Half Century', 1, None, True),
 1097: (None, 1, None, False),
 3638: (r'ACT I\n\nAt the most wretched hour', 1, None, False),
 470:  (r'I\. Introductory Remarks on the Importance of Orthodoxy', 1, "\nTHE END", False),
 65688:(r'INTRODUCTION\n\nTHE PLAN OF THIS BOOK', 1, "Transcriber's Note:", False),
 59239:(r'A SERMON ON INNS\n\nTHE sea was a pale elfin green', 1, "● Transcriber’s Notes", True),
 557:  (r"WELAND'S SWORD\n\nPuck's Song", 1, None, False),
 3006: (None, 1, None, False),
 21249:(r'CLAYHANGER\n\nBY ARNOLD BENNETT\n\nVOLUME ONE, CHAPTER ONE\.', 1, None, False),
 10658:(r'BOOK I\nHER START IN LIFE', 2, None, False),
 1463: (r'THE PRIVATE PAPERS OF HENRY RYECROFT', 1, None, False),
 283:  (None, 1, None, False),
 2948: (None, 1, None, False),
 2604: (r'Part 1 — Cambridge\n\nI', 1, None, False),
 4300: (r'— I —\n\n\[ 1 \]', 1, None, False),
 351:  (None, 1, None, False),
 1906: (r'CHAPTER I\. WASTE LANDS', 2, None, True),
}

def nth(t, pat, n):
    idx = [m.start() for m in re.finditer(pat, t)]
    if not idx: return -1
    k = n - 1 if n > 0 else len(idx) + n
    return idx[k] if 0 <= k < len(idx) else -1

for i, (start, sn, tail, strip_us) in R.items():
    t = (SRC / ("%d.txt" % i)).read_text(encoding="utf-8")
    ok = True
    if start:
        s = nth(t, start, sn)
        if s < 0:
            ok = False
        else:
            t = t[s:]
    if tail:
        e = nth(t, tail, 1)
        if e > 0: t = t[:e]
    if strip_us:
        t = t.replace("_", "")
    t = re.sub(r'(?m)^[ \t]*[-—=]{4,}[ \t]*$', '', t)
    t = re.sub(r'(?m)^[ \t]+$', '', t)
    t = re.sub(r'\n{3,}', '\n\n', t).strip("\n") + "\n"
    (DST / ("%d.txt" % i)).write_text(t, encoding="utf-8", newline="\n")
    print("=" * 66)
    print(i, "ok" if ok else "START-MISS", len(re.sub(r'\s', '', t)), "us", t.count("_"))
    print("HEAD:", t[:200].replace("\n", "\\n"))
    print("TAIL:", t[-200:].replace("\n", "\\n"))
