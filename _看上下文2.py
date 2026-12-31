# -*- coding: utf-8 -*-
import re
from pathlib import Path
ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

t = (ROOT / "英文" / "1228.txt").read_text(encoding="utf-8")
print("== 1228 找正文首句")
for m in re.finditer(r'When on board H\.M\.S', t):
    print("  pos", m.start(), repr(t[m.start() - 120:m.start() + 100]))

print("== 1228 INTRODUCTION 行")
for m in re.finditer(r'(?m)^INTRODUCTION\.?\s*$', t):
    print("  pos", m.start(), repr(t[m.start():m.start() + 80]))

t = (ROOT / "英文" / "15489.txt").read_text(encoding="utf-8")
print("== 15489 DREAMS HAVE A MEANING")
for m in re.finditer(r'DREAMS HAVE A MEANING', t):
    print("  pos", m.start(), repr(t[m.start() - 80:m.start() + 60]))

t = (ROOT / "英文" / "46333.txt").read_text(encoding="utf-8")
print("== 46333 THE SOCIAL CONTRACT")
for m in re.finditer(r'THE SOCIAL CONTRACT', t):
    print("  pos", m.start(), repr(t[m.start() - 100:m.start() + 120]))

t = (ROOT / "英文" / "944.txt").read_text(encoding="utf-8")
print("== 944 前 4300 尾段")
print(repr(t[3300:4300]))
