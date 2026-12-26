# -*- coding: utf-8 -*-
import io, re, os
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
t = io.open('英文/1342.txt', encoding='utf-8').read()
body = t
body = re.sub(r'\[Illustration[\s\S]*?\]\s*', '', body)
lines = body.split('\n')
ch = [(i, lines[i]) for i in range(len(lines)) if re.match(r'^ ?[Cc]hapter', lines[i])][:6]
for c in ch: print(c[0], repr(c[1]))
print('总行', len(lines))
# 检查 Illustration 删除范围是否吞掉大段
idxs = [m.start() for m in re.finditer(r'\[Illustration', body)]
print('剩余 Illustration 数', len(idxs))
