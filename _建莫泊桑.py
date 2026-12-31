# -*- coding: utf-8 -*-
import io, os, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

p1 = io.open('译文/_莫泊桑_1.txt', encoding='utf-8').read().strip()
p2 = io.open('译文/_莫泊桑_2.txt', encoding='utf-8').read().strip()
head = ('莫泊桑短篇选\n\n〔法〕居伊·德·莫泊桑 著　Quiddre Read 译\n\n'
        '（两篇：项链、幸福 · 1884 年 · 据法文原文自译）\n\n')
zh = head + p1 + '\n\n' + p2 + '\n'
io.open('译文/莫泊桑短篇选.txt', 'w', encoding='utf-8').write(zh)

r1 = io.open('原文/fr/_La_Parure.txt', encoding='utf-8').read().strip()
r2 = io.open('原文/fr/_Le_Bonheur.txt', encoding='utf-8').read().strip()
r2 = r2.split('[Illustration')[0].strip()
ru = 'LA PARURE\n\n' + r1 + '\n\nLE BONHEUR\n\n' + r2 + '\n'
io.open('原文/fr/莫泊桑短篇选_fr.txt', 'w', encoding='utf-8').write(ru)

c = opencc.OpenCC('s2tw')
io.open('译文/繁体/莫泊桑短篇选.txt', 'w', encoding='utf-8').write(c.convert(zh))
print('zh', len(zh), 'fr', len(ru))
