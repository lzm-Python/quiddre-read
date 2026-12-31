import re, json
from pathlib import Path

SRC = Path("_cut8"); DST = Path("英文"); DST.mkdir(exist_ok=True)

# id: (起始锚点, 第几次出现(1起,负数从尾数), 尾部锚点或None, 是否去下划线)
RULES = {
 159:  ("INTRODUCTION.", 1, None, True),
 1013: ("I.\nMr. Bedford Meets Mr. Cavor at Lympne", 1, None, True),
 718:  ("BOOK THE FIRST\nTHE DAYS BEFORE TONO-BUNGAY WAS INVENTED", 1, None, False),
 7308: ("Chapter the First\n\nBeginnings, and the Bazaar", 1, None, False),
 6424: ("A NOTE TO THE READER", 1, None, False),
 524:  ("CHAPTER THE FIRST\n\nANN VERONICA TALKS TO HER FATHER", 1, None, False),
 39162:("BOOK I\n\nTHE MAKING OF KIPPS", 1, "\nTHE END", False),
 1695: ("CHAPTER I.\nTHE TWO POETS OF SAFFRON PARK", 1, None, False),
 5265: ("I. A DISCUSSION SOMEWHAT IN THE AIR", 1, None, False),
 1718: ("PART I\nTHE ENIGMAS OF INNOCENT SMITH\n\nChapter I", 1, None, False),
 1720: ("THE MAN WHO KNEW TOO MUCH\n\nI. THE FACE IN THE TARGET", 1, None, False),
 1696: ("Chapter 1. The Tremendous Adventures of Major Brown", 1, None, False),
 20058:("BOOK I\n\n_THE NAPOLEON OF NOTTING HILL_", 1, "\n_Mr. Lane's New Fiction_", True),
 130:  ("ORTHODOXY\n\nby\n\nGILBERT K. CHESTERTON", 1, None, False),
 3825: ("PREFACE TO PYGMALION.", 1, None, False),
 3328: ("EPISTLE DEDICATORY TO ARTHUR BINGHAM WALKLEY", 1, None, False),
 3790: ("MAJOR BARBARA\n\nBERNARD SHAW", 1, None, False),
 4023: ("CANDIDA\n\nBERNARD SHAW", 1, None, False),
 3618: ("INTRODUCTION\n\nTo the irreverent", 1, None, True),
 3543: ("HEARTBREAK HOUSE\n\nA FANTASIA", 1, None, False),
 1188: ("THE LAIR OF THE WHITE WORM", 1, None, False),
 3781: ("Chapter I\n\nA Summons in the Night", 1, None, False),
 3095: ('FROM "THE JOURNAL OF OCCULTISM"', 1, None, False),
 2520: ("FORE-GLIMPSE", 1, None, False),
 1685: ("Chapter I\n\nIn Which We Begin not to Understand", 1, "\n  [Transcriber", False),
 75181:("BOOK ONE\n\n                               CHAPTER I", 1, "    [Transcriber", True),
 75182:("VOLUME TWO\n\n                         BOOK TWO (Continued)", 1, "\n    [Transcriber", True),
 70875:("ARROWSMITH\n\nCHAPTER I", 1, "Typographical errors corrected", False),
 72609:("CHAPTER I\n\n                                   I", 1, "TRANSCRIBER NOTES", False),
 61085:("  chapter 1\n\nEverybody was drunk", 1, "  Here ends _The Inquest_", True),
 1321: ("I. THE BURIAL OF THE DEAD", 2, None, True),
 284:  ("BOOK ONE\n\nChapter 1", 1, "=Transcriber", False),
 1240: ("PREFACE\n\nIn writing THE PLAYBOY", 1, "THE PLAYBOY OF THE WESTERN WORLD was first produced", True),
 2908: ("STRIFE\n\nA DRAMA IN THREE ACTS", 1, None, False),
}

def nth(t, anchor, n):
    idx = [m.start() for m in re.finditer(re.escape(anchor), t)]
    if not idx:
        return -1
    k = n - 1 if n > 0 else len(idx) + n
    if k < 0 or k >= len(idx):
        return -1
    return idx[k]

report = {}
for i, (start, sn, tail, strip_us) in RULES.items():
    t = (SRC / ("%d.txt" % i)).read_text(encoding="utf-8").replace("\r\n", "\n")
    s = nth(t, start, sn)
    ok1 = s >= 0
    if ok1:
        t = t[s:]
    if tail:
        e = nth(t, tail, 1)
        if e > 0:
            t = t[:e]
        else:
            report.setdefault("tail_miss", []).append(i)
    a = t.find("BOOKS BY")
    if i == 75181 and a > 0:
        t = t[:a]
    # 收尾行清理
    t = re.sub(r'\n\s*(\*\s*){3,}\n?$', '\n', t)
    t = re.sub(r'\n+(?:THE END|The End|THE  END)\s*$', '\n\nTHE END\n', t)
    if strip_us:
        t = t.replace("_", "")
    t = re.sub(r'[ \t]+$', '', t, flags=re.M)
    t = re.sub(r'\n{3,}', '\n\n', t).strip("\n") + "\n"
    (DST / ("%d.txt" % i)).write_text(t, encoding="utf-8", newline="\n")
    print("=" * 70)
    print(i, "startok" if ok1 else "START-MISS", len(t))
    print("HEAD:", t[:300].replace("\n", "\\n"))
    print("TAIL:", t[-260:].replace("\n", "\\n"))
print(report)
