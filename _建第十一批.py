# -*- coding: utf-8 -*-
import io, os, re, json, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

# ===== 毁灭 第十一章 =====
t = io.open('译文/毁灭.txt', encoding='utf-8').read()
body = t[t.find('一　莫罗兹卡'):]
body = body.split('十一　苦役')[0].strip()
ch11 = io.open('译文/_毁灭_11.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一至十一章，共十七章）\n\n')
zh = head + body + '\n\n' + ch11 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
if '十一　苦役' not in ru:
    ru = ru.rstrip() + '\n\n十一　苦役\n\n' + io.open('原文/ru/_razgrom_11.txt', encoding='utf-8').read().strip() + '\n'
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)

# ===== 都德短篇选 四篇 =====
parts = []
for f in ('_都德_1.txt', '_都德_2.txt', '_都德_3.txt', '_都德_4.txt'):
    parts.append(io.open('译文/' + f, encoding='utf-8').read().strip())
head = ('都德短篇选\n\n〔法〕阿尔封斯·都德 著　Quiddre Read 译\n\n'
        '（四篇：最后一课、柏林之围、一局台球、高尼勒师傅的秘密 · 1866—1873 年 · 据法文原文自译）\n\n')
zh2 = head + '\n\n'.join(parts) + '\n'
io.open('译文/都德短篇选.txt', 'w', encoding='utf-8').write(zh2)
io.open('译文/繁体/都德短篇选.txt', 'w', encoding='utf-8').write(c.convert(zh2))

fr = io.open('原文/fr/都德短篇选_fr.txt', encoding='utf-8').read()
if 'SECRET DE MAÎTRE CORNILLE' not in fr.upper():
    add = io.open('原文/fr/_Le_Secret_de_maitre_Cornille.txt', encoding='utf-8').read().strip()
    fr = fr.rstrip() + '\n\n' + add + '\n'
    io.open('原文/fr/都德短篇选_fr.txt', 'w', encoding='utf-8').write(fr)

d = json.load(io.open('译作.json', encoding='utf-8'))
for x in d['books']:
    if x['id'] == 'tr-razgrom':
        x['note'] = '1927 年首版，早于 1928，美国已进入公有领域。连载中：已译第一至十一章（共十七章）。'
    if x['id'] == 'tr-daudet':
        x['note'] = '四篇：最后一课、柏林之围、一局台球、高尼勒师傅的秘密。作者 1897 年卒，作品早已进入公有领域。'
        x['orig_title'] = 'La Dernière Classe · Le Siège de Berlin · La Partie de billard · Le Secret de maître Cornille'
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('毁灭', len(zh), '都德', len(zh2))
