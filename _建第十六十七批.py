# -*- coding: utf-8 -*-
import io, os, json, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

T16, T17 = '十六　泥沼', '十七　十九人'

t = io.open('译文/毁灭.txt', encoding='utf-8').read()
body = t[t.find('一　莫罗兹卡'):]
body = body.split(T16)[0].strip()
c16 = io.open('译文/_毁灭_16.txt', encoding='utf-8').read().strip()
c17 = io.open('译文/_毁灭_17.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 全本 · 共十七章）\n\n')
zh = head + body + '\n\n' + c16 + '\n\n' + c17 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
for title, f in ((T16, '_razgrom_16.txt'), (T17, '_razgrom_17.txt')):
    if title not in ru:
        r = io.open('原文/ru/' + f, encoding='utf-8').read()
        for h in ('XVI. Трясина', 'XVII. Девятнадцать'):
            r = r.replace(h, '')
        ru = ru.rstrip() + '\n\n' + title + '\n\n' + r.strip() + '\n'
io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)

d = json.load(io.open('译作.json', encoding='utf-8'))
for x in d['books']:
    if x['id'] == 'tr-razgrom':
        x['title'] = '毁灭'
        x['note'] = '1927 年首版，早于 1928，美国已进入公有领域。全本十七章，已译完。'
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('毁灭', len(zh))
