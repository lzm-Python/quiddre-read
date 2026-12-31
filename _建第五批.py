# -*- coding: utf-8 -*-
import io, os, re, opencc, json
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

# ===== 毁灭 第五章 =====
t = io.open('译文/毁灭.txt', encoding='utf-8').read()
body = t[t.find('一　莫罗兹卡'):]
body = body.split('五　庄稼汉与')[0].strip()
ch5 = io.open('译文/_毁灭_5.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一至五章，共十七章）\n\n')
zh = head + body + '\n\n' + ch5 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
if '五　庄稼汉与' not in ru:
    seg = io.open('原文/ru/_razgrom_5.txt', encoding='utf-8').read()
    seg = re.sub(r"(?m)^\s*V\.?\s*Мужики.*$", "", seg)
    ru = ru.rstrip() + '\n\n五　庄稼汉与「煤帮」\n\n' + seg.strip() + '\n'
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)

# ===== 都德《最后一课》=====
d1 = io.open('译文/_都德_1.txt', encoding='utf-8').read().strip()
head = ('最后一课\n\n〔法〕阿尔封斯·都德 著　Quiddre Read 译\n\n'
        '（1873 年 · 收于《月曜日故事集》 · 据法文原文自译）\n\n')
zh2 = head + d1 + '\n'
io.open('译文/最后一课.txt', 'w', encoding='utf-8').write(zh2)
io.open('译文/繁体/最后一课.txt', 'w', encoding='utf-8').write(c.convert(zh2))
fr = io.open('原文/fr/_La_Derniere_Classe.txt', encoding='utf-8').read().strip()
io.open('原文/fr/最后一课_fr.txt', 'w', encoding='utf-8').write(fr + '\n')

d = json.load(io.open('译作.json', encoding='utf-8'))
for b in d['books']:
    if b['id'] == 'tr-razgrom':
        b['note'] = '1927 年首版，早于 1928，美国已进入公有领域。连载中：已译第一至五章（共十七章）。'
if not any(b['id'] == 'tr-derniere-classe' for b in d['books']):
    d['books'].append({
        "id": "tr-derniere-classe", "title": "最后一课", "author": "〔法〕阿尔封斯·都德", "cat": "译林",
        "file": "译文/最后一课.txt", "file_hant": "译文/繁体/最后一课.txt",
        "orig": "原文/fr/最后一课_fr.txt", "orig_title": "La Dernière Classe",
        "year": "1873",
        "note": "短篇，收于《月曜日故事集》。作者 1897 年卒，作品早已进入公有领域。"})
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('毁灭', len(zh), '都德', len(zh2), '条目', len(d['books']))
