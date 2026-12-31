# -*- coding: utf-8 -*-
import re
from pathlib import Path
ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

# 5267 切到 CHAPTER I
p = ROOT / "英文" / "5267.txt"
t = p.read_text(encoding="utf-8")
i = t.find("CHAPTER I\n\nTHE MAGNET ATTRACTING")
print("5267", i, repr(t[i:i+120]))
if i > 0:
    p.write_text(t[i:], encoding="utf-8", newline='\n')

# 102 切到 A Whisper
p = ROOT / "英文" / "102.txt"
t = p.read_text(encoding="utf-8")
i = t.find("A Whisper\n\nto the Reader.")
print("102", i, repr(t[i:i+120]))
if i > 0:
    p.write_text(t[i:], encoding="utf-8", newline='\n')

# 154 去掉乱码行
p = ROOT / "英文" / "154.txt"
t = p.read_text(encoding="utf-8")
t = t.replace("JTABLE 5 27 1\n\n", "")
p.write_text(t, encoding="utf-8", newline='\n')
print("154", repr(t[:200]))

# 6593 补回章标题
p = ROOT / "英文" / "6593.txt"
t = p.read_text(encoding="utf-8")
i = t.find("An author ought to consider")
j = t.rfind("Chapter i", 20000, i)
print("6593 j", j, repr(t[j:j+180]))
if j > 0:
    p.write_text(t[j:], encoding="utf-8", newline='\n')

for gid in ["5267", "102", "154", "6593"]:
    t = (ROOT / "英文" / ("%s.txt" % gid)).read_text(encoding="utf-8")
    print("%6s %8d | %s" % (gid, len(re.sub(r'\s', '', t)), t[:110].replace("\n", " / ")))
