# -*- coding: utf-8 -*-
import io, os, re, json, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

# ===== 毁灭 第八章 =====
t = io.open('译文/毁灭.txt', encoding='utf-8').read()
body = t[t.find('一　莫罗兹卡'):]
body = body.split('八　第一场交锋')[0].strip()
ch8 = io.open('译文/_毁灭_8.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一至八章，共十七章）\n\n')
zh = head + body + '\n\n' + ch8 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
if '八　第一场交锋' not in ru:
    ru = ru.rstrip() + '\n\n八　第一场交锋\n\n' + io.open('原文/ru/_razgrom_8.txt', encoding='utf-8').read().strip() + '\n'
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)

# ===== 莫泊桑短篇选 第四篇《两个朋友》 =====
parts = []
for i in (1, 2, 3, 4):
    parts.append(io.open('译文/_莫泊桑_%d.txt' % i, encoding='utf-8').read().strip())
head = ('莫泊桑短篇选\n\n〔法〕居伊·德·莫泊桑 著　Quiddre Read 译\n\n'
        '（四篇：项链、幸福、老人、两个朋友 · 1882—1885 · 据法文原文自译）\n\n')
zh2 = head + '\n\n'.join(parts) + '\n'
io.open('译文/莫泊桑短篇选.txt', 'w', encoding='utf-8').write(zh2)
io.open('译文/繁体/莫泊桑短篇选.txt', 'w', encoding='utf-8').write(c.convert(zh2))

fr = []
for f in ('_La_Parure.txt', '_Le_Bonheur.txt', '_Le_Vieux.txt', '_Deux_Amis.txt'):
    fr.append(io.open('原文/fr/' + f, encoding='utf-8').read().strip())
io.open('原文/fr/莫泊桑短篇选_fr.txt', 'w', encoding='utf-8').write('\n\n'.join(fr) + '\n')

d = json.load(io.open('译作.json', encoding='utf-8'))
for x in d['books']:
    if x['id'] == 'tr-razgrom':
        x['note'] = '1927 年首版，早于 1928，美国已进入公有领域。连载中：已译第一至八章（共十七章）。'
    if x['id'] == 'tr-maupassant':
        x['orig_title'] = 'La Parure · Le Bonheur · Le Vieux · Deux amis'
        x['note'] = '四篇：项链、幸福、老人、两个朋友。作者 1893 年卒，作品早已进入公有领域。'
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('毁灭', len(zh), '莫泊桑', len(zh2))
