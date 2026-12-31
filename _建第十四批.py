# -*- coding: utf-8 -*-
import io, os, json, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

# ===== 羊脂球 拼稿 =====
a = io.open('译文/羊脂球.txt', encoding='utf-8').read().strip()
b = io.open('译文/_羊脂球_b.txt', encoding='utf-8').read().strip()
full = a + '\n\n' + b + '\n'
io.open('译文/羊脂球.txt', 'w', encoding='utf-8').write(full)
io.open('译文/繁体/羊脂球.txt', 'w', encoding='utf-8').write(c.convert(full))
fr = io.open('原文/fr/_Boule_de_Suif.txt', encoding='utf-8').read().strip()
io.open('原文/fr/羊脂球_fr.txt', 'w', encoding='utf-8').write('BOULE DE SUIF\n\n' + fr + '\n')

# ===== 毁灭 第十四章 =====
t = io.open('译文/毁灭.txt', encoding='utf-8').read()
body = t[t.find('一　莫罗兹卡'):]
body = body.split('十四　梅捷利察的侦察')[0].strip()
ch14 = io.open('译文/_毁灭_14.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一至十四章，共十七章）\n\n')
zh = head + body + '\n\n' + ch14 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
if '十四　梅捷利察的侦察' not in ru:
    r14 = io.open('原文/ru/_razgrom_14.txt', encoding='utf-8').read().replace('XIV. Разведка Метелицы', '').strip()
    ru = ru.rstrip() + '\n\n十四　梅捷利察的侦察\n\n' + r14 + '\n'
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)

d = json.load(io.open('译作.json', encoding='utf-8'))
for x in d['books']:
    if x['id'] == 'tr-razgrom':
        x['note'] = '1927 年首版，早于 1928，美国已进入公有领域。连载中：已译第一至十四章（共十七章）。'
if not any(x['id'] == 'tr-boule' for x in d['books']):
    d['books'].append({
        "id": "tr-boule",
        "title": "羊脂球",
        "author": "〔法〕居伊·德·莫泊桑",
        "file": "译文/羊脂球.txt",
        "file_hant": "译文/繁体/羊脂球.txt",
        "orig": "原文/fr/羊脂球_fr.txt",
        "orig_title": "Boule de Suif",
        "year": "1880",
        "cat": "译林",
        "note": "1880 年收于《梅塘夜话》。作者 1893 年卒，作品早已进入公有领域。"
})
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('羊脂球', len(full), '毁灭', len(zh))
