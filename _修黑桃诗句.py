# -*- coding: utf-8 -*-
import io, os, json, opencc, re
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')
t = io.open('译文/黑桃皇后.txt', encoding='utf-8').read()
a = t.find('逢到阴雨天')
b = t.find('办的就是这种事。') + len('办的就是这种事。')
block = t[a:b]
block2 = re.sub(r'\n{2,}', '\n', block).strip()
t = t[:a] + block2 + t[b:]
io.open('译文/黑桃皇后.txt', 'w', encoding='utf-8').write(t)
io.open('译文/繁体/黑桃皇后.txt', 'w', encoding='utf-8').write(c.convert(t))
print(repr(t[a-40:a+120]))
print(len(t))
