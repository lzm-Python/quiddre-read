# -*- coding: utf-8 -*-
import io, re, os
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
t = io.open('英文/1342.txt', encoding='utf-8').read()
for i, l in enumerate(t.split('\n')):
    if re.search(r'[Cc]hapter\s+[IVX1]', l) and len(l) < 40:
        print(i, repr(l))
        if i > 1500: break
