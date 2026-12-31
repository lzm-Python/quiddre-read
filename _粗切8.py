import re
from pathlib import Path

IDS = [159,1013,718,7308,6424,524,39162,1695,5265,1718,1720,1696,20058,130,
       3825,3328,3790,4023,3618,3543,1188,3781,3095,2520,1685,
       75181,75182,70875,72609,61085,1321,284,1240,2908]

raw = Path("_raw8"); out = Path("_cut8"); out.mkdir(exist_ok=True)

HEADRE = re.compile(r'^(Produced by|E-text prepared by|Etext prepared by|Prepared by|Transcribed from|Transcriber.s Note|Scanned by|HTML version|Proofed by|This eBook was produced by|Updated editions will)', re.I)

def cut(i):
    t = (raw / ("%d.txt" % i)).read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n")
    s = re.search(r'\*\*\* ?START OF[^\n]*\n', t)
    if s:
        t = t[s.end():]
    e = re.search(r'\*\*\* ?END OF', t)
    if e:
        t = t[:e.start()]
    m = re.search(r'End of (the )?Project Gutenberg', t)
    if m:
        t = t[:m.start()]
    # 去掉开头抬头块
    lines = t.split("\n")
    k = 0
    while k < len(lines) and (not lines[k].strip() or HEADRE.match(lines[k].strip())):
        k += 1
    # 抬头块可能跨多行：跳到其后第一个空行
    if k < len(lines) and k > 0 and not lines[k].strip():
        k += 1
    t = "\n".join(lines[k:])
    t = t.replace("\r", "")
    t = re.sub(r'\n{3,}', "\n\n", t)
    return t.strip("\n") + "\n"

for i in IDS:
    body = cut(i)
    (out / ("%d.txt" % i)).write_text(body, encoding="utf-8", newline="\n")
    print("="*70)
    print(i, len(body))
    print("HEAD:", body[:520].replace("\n", "\\n"))
    print("TAIL:", body[-420:].replace("\n", "\\n"))
