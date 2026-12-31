import re
from pathlib import Path

IDS = [159,1013,718,7308,6424,524,39162,1695,5265,1718,1720,1696,20058,130,
       3825,3328,3790,4023,3618,3543,1188,3781,3095,2520,1685,
       75181,75182,70875,72609,61085,1321,284,1240,2908]

def drop_contents(t, title):
    i = t.find("CONTENTS\n")
    if i < 0:
        return t
    j = t.find("\n\n" + title + "\n", i)
    if j < 0:
        return t
    return t[:i] + t[j+2:]

for i in IDS:
    p = Path("英文") / ("%d.txt" % i)
    t = p.read_text(encoding="utf-8")
    if i == 6424:
        t = drop_contents(t, "A MODERN UTOPIA")
    if i == 130:
        t = drop_contents(t, "ORTHODOXY")
    t = t.replace("_", "")
    # 去掉插图说明块（可能跨行，到 ] 结束）
    t = re.sub(r'\[Illustration[^\]]*\]\n*', '', t, flags=re.S)
    # 去掉只有符号的分隔行
    t = re.sub(r'(?m)^[ \t]*[*=\-–—~#·\.\s]{4,}[ \t]*$\n?', '', t)
    t = re.sub(r'(?m)^[ \t]+$', '', t)
    t = re.sub(r'\n{3,}', '\n\n', t).strip("\n") + "\n"
    p.write_text(t, encoding="utf-8", newline="\n")
    n = len(re.sub(r'\s', '', t))
    print(i, n, t.count("_"), "| first:", t[:60].replace("\n", " / "), "| last:", t[-60:].replace("\n", " / "))
