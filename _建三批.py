# -*- coding: utf-8 -*-
import io, os, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

# ---- 莫泊桑 ----
p = [io.open(f'译文/_莫泊桑_{i}.txt', encoding='utf-8').read().strip() for i in (1, 2, 3)]
head = ('莫泊桑短篇选\n\n〔法〕居伊·德·莫泊桑 著　Quiddre Read 译\n\n'
        '（三篇：项链、幸福、老人 · 1884 年 · 据法文原文自译）\n\n')
zh = head + '\n\n'.join(p) + '\n'
io.open('译文/莫泊桑短篇选.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/莫泊桑短篇选.txt', 'w', encoding='utf-8').write(c.convert(zh))

r = []
for name, title in [('_La_Parure', 'LA PARURE'), ('_Le_Bonheur', 'LE BONHEUR'), ('_Le_Vieux', 'LE VIEUX')]:
    t = io.open(f'原文/fr/{name}.txt', encoding='utf-8').read().strip()
    t = t.split('[Illustration')[0].strip()
    t = t.split('\nUN LÂCHE')[0].strip()
    r.append(title + '\n\n' + t)
io.open('原文/fr/莫泊桑短篇选_fr.txt', 'w', encoding='utf-8').write('\n\n'.join(r) + '\n')

# ---- 毁灭 ----
ch1 = io.open('译文/毁灭.txt', encoding='utf-8').read()
body1 = ch1[ch1.find('一　莫罗兹卡'):].strip()
# 只保留第一、二章（到第二章末）
body1 = body1.split('三　第六种感觉')[0].strip()
ch3 = io.open('译文/_毁灭_3.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一至三章，共十七章）\n\n')
zh2 = head + body1 + '\n\n' + ch3 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh2)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh2))

s = io.open('原文/ru/_razgrom_full.txt', encoding='utf-8').read()
ru1 = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
if 'III. Шестое чувство' not in ru1:
    a = s.find('III. Шестое чувство')
    b = s.find('IV. Один', a)
    ru3 = s[a:b].strip()
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(
        ru1.rstrip() + '\n\n三　第六种感觉\n\n' + ru3 + '\n')

# ---- 芥川 ----
j = io.open('译文/_芥川_1.txt', encoding='utf-8').read().strip()
head = ('罗生门\n\n〔日〕芥川龙之介 著　Quiddre Read 译\n\n（1915 年 · 据日文原文自译）\n\n')
zh3 = head + j + '\n'
io.open('译文/罗生门.txt', 'w', encoding='utf-8').write(zh3)
io.open('译文/繁体/罗生门.txt', 'w', encoding='utf-8').write(c.convert(zh3))
src = io.open('原文/ja/_羅生門.txt', encoding='utf-8').read().strip()
io.open('原文/ja/罗生门_ja.txt', 'w', encoding='utf-8').write(src + '\n')

print('莫泊桑', len(zh), '毁灭', len(zh2), '芥川', len(zh3))
