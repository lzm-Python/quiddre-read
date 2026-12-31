# -*- coding: utf-8 -*-
import io, os, json, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

TITLE = '十五　三死'

t = io.open('译文/毁灭.txt', encoding='utf-8').read()
body = t[t.find('一　莫罗兹卡'):]
body = body.split(TITLE)[0].strip()
ch = io.open('译文/_毁灭_15.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一至十五章，共十七章）\n\n')
zh = head + body + '\n\n' + ch + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
if TITLE not in ru:
    r = io.open('原文/ru/_razgrom_15.txt', encoding='utf-8').read().replace('XV. Три смерти', '').strip()
    ru = ru.rstrip() + '\n\n' + TITLE + '\n\n' + r + '\n'
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)

d = json.load(io.open('译作.json', encoding='utf-8'))
for x in d['books']:
    if x['id'] == 'tr-razgrom':
        x['note'] = '1927 年首版，早于 1928，美国已进入公有领域。连载中：已译第一至十五章（共十七章）。'
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('毁灭', len(zh))
