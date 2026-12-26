# -*- coding: utf-8 -*-
import io, os, re, opencc, json
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

# ===== 毁灭 第六章 =====
t = io.open('译文/毁灭.txt', encoding='utf-8').read()
body = t[t.find('一　莫罗兹卡'):]
body = body.split('六　列文森')[0].strip()
ch6 = io.open('译文/_毁灭_6.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一至六章，共十七章）\n\n')
zh = head + body + '\n\n' + ch6 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
if '六　列文森' not in ru:
    seg = io.open('原文/ru/_razgrom_6.txt', encoding='utf-8').read()
    seg = re.sub(r"(?m)^\s*VI\.?\s*Левинсон\s*$", "", seg)
    ru = ru.rstrip() + '\n\n六　列文森\n\n' + seg.strip() + '\n'
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)

# ===== 都德短篇选（两篇）=====
a = io.open('译文/_都德_1.txt', encoding='utf-8').read().strip()
b = io.open('译文/_都德_2.txt', encoding='utf-8').read().strip()
head = ('都德短篇选\n\n〔法〕阿尔封斯·都德 著　Quiddre Read 译\n\n'
        '（两篇：最后一课、柏林之围 · 1873 年 · 收于《月曜日故事集》 · 据法文原文自译）\n\n')
zh2 = head + a + '\n\n' + b + '\n'
io.open('译文/都德短篇选.txt', 'w', encoding='utf-8').write(zh2)
io.open('译文/繁体/都德短篇选.txt', 'w', encoding='utf-8').write(c.convert(zh2))

f1 = io.open('原文/fr/_La_Derniere_Classe.txt', encoding='utf-8').read().strip()
f2 = io.open('原文/fr/_Le_Siege_de_Berlin.txt', encoding='utf-8').read().strip()
io.open('原文/fr/都德短篇选_fr.txt', 'w', encoding='utf-8').write(f1 + '\n\n' + f2 + '\n')

for f in ('译文/最后一课.txt', '译文/繁体/最后一课.txt', '原文/fr/最后一课_fr.txt'):
    if os.path.exists(f):
        os.remove(f)

d = json.load(io.open('译作.json', encoding='utf-8'))
d['books'] = [x for x in d['books'] if x['id'] != 'tr-derniere-classe']
for x in d['books']:
    if x['id'] == 'tr-razgrom':
        x['note'] = '1927 年首版，早于 1928，美国已进入公有领域。连载中：已译第一至六章（共十七章）。'
d['books'].append({
    "id": "tr-daudet", "title": "都德短篇选", "author": "〔法〕阿尔封斯·都德", "cat": "译林",
    "file": "译文/都德短篇选.txt", "file_hant": "译文/繁体/都德短篇选.txt",
    "orig": "原文/fr/都德短篇选_fr.txt",
    "orig_title": "La Dernière Classe · Le Siège de Berlin",
    "year": "1873",
    "note": "两篇：最后一课、柏林之围。作者 1897 年卒，作品早已进入公有领域。"})
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('毁灭', len(zh), '都德', len(zh2), '条目', len(d['books']))
