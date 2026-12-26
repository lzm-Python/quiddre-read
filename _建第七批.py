# -*- coding: utf-8 -*-
import io, os, re, opencc, json
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

# ===== 毁灭 第七章 =====
t = io.open('译文/毁灭.txt', encoding='utf-8').read()
body = t[t.find('一　莫罗兹卡'):]
body = body.split('七　敌人')[0].strip()
ch7 = io.open('译文/_毁灭_7.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一至七章，共十七章）\n\n')
zh = head + body + '\n\n' + ch7 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
if '七　敌人' not in ru:
    seg = io.open('原文/ru/_razgrom_7.txt', encoding='utf-8').read()
    seg = re.sub(r"(?m)^\s*VII\.?\s*Враги\s*$", "", seg)
    ru = ru.rstrip() + '\n\n七　敌人\n\n' + seg.strip() + '\n'
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)

# ===== 都德短篇选（三篇）=====
a = io.open('译文/_都德_1.txt', encoding='utf-8').read().strip()
b = io.open('译文/_都德_2.txt', encoding='utf-8').read().strip()
e = io.open('译文/_都德_3.txt', encoding='utf-8').read().strip()
head = ('都德短篇选\n\n〔法〕阿尔封斯·都德 著　Quiddre Read 译\n\n'
        '（三篇：最后一课、柏林之围、一局台球 · 1873 年 · 收于《月曜日故事集》 · 据法文原文自译）\n\n')
zh2 = head + a + '\n\n' + b + '\n\n' + e + '\n'
io.open('译文/都德短篇选.txt', 'w', encoding='utf-8').write(zh2)
io.open('译文/繁体/都德短篇选.txt', 'w', encoding='utf-8').write(c.convert(zh2))

f1 = io.open('原文/fr/_La_Derniere_Classe.txt', encoding='utf-8').read().strip()
f2 = io.open('原文/fr/_Le_Siege_de_Berlin.txt', encoding='utf-8').read().strip()
f3 = io.open('原文/fr/_La_Partie_de_Billard.txt', encoding='utf-8').read().strip()
io.open('原文/fr/都德短篇选_fr.txt', 'w', encoding='utf-8').write(f1 + '\n\n' + f2 + '\n\n' + f3 + '\n')

d = json.load(io.open('译作.json', encoding='utf-8'))
for x in d['books']:
    if x['id'] == 'tr-razgrom':
        x['note'] = '1927 年首版，早于 1928，美国已进入公有领域。连载中：已译第一至七章（共十七章）。'
    if x['id'] == 'tr-daudet':
        x['orig_title'] = 'La Dernière Classe · Le Siège de Berlin · La Partie de billard'
        x['note'] = '三篇：最后一课、柏林之围、一局台球。作者 1897 年卒，作品早已进入公有领域。'
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('毁灭', len(zh), '都德', len(zh2))
