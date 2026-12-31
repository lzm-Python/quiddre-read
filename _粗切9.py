import re
from pathlib import Path

IDS = [107,143,2369,69730,1056,910,1164,60097,11696,12163,1047,11640,1264,
       76323,3329,13084,1097,3638,470,65688,59239,557,3006,21249,10658,1463,
       283,2948,2604,4300,351,1906]

raw = Path("_raw9"); out = Path("_cut9"); out.mkdir(exist_ok=True)
HEADRE = re.compile(r'^(Produced by|E-text prepared by|Etext prepared by|Prepared by|Transcribed from|Transcriber.s Note|Scanned by|HTML version|Proofed by|This eBook was produced by|Updated editions will|Distributed Proofreading)', re.I)

for i in IDS:
    t = (raw / ("%d.txt" % i)).read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n")
    s = re.search(r'\*\*\* ?START OF[^\n]*\n', t)
    if s: t = t[s.end():]
    e = re.search(r'\*\*\* ?END OF', t)
    if e: t = t[:e.start()]
    m = re.search(r'End of (the )?Project Gutenberg', t)
    if m: t = t[:m.start()]
    lines = t.split("\n"); k = 0
    while k < len(lines) and (not lines[k].strip() or HEADRE.match(lines[k].strip()) or lines[k].strip().startswith(("at http", "by The Internet", "file was produced"))):
        k += 1
    t = "\n".join(lines[k:])
    t = re.sub(r'\n{3,}', "\n\n", t).strip("\n") + "\n"
    (out / ("%d.txt" % i)).write_text(t, encoding="utf-8", newline="\n")
    print("=" * 66)
    print(i, len(t))
    print("HEAD:", t[:340].replace("\n", "\\n"))
    print("TAIL:", t[-240:].replace("\n", "\\n"))
