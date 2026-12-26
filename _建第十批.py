# -*- coding: utf-8 -*-
import io, os, re, json, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

# 清理第九章残留英文
for p, a, b in [('译文/_毁灭_9.txt', '他只 barely 用嘴唇碰了碰她', '他只轻轻用嘴唇碰了碰她')]:
    t = io.open(p, encoding='utf-8').read()
    io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))

# 清理第五篇中文残留英文
p = '译文/_契诃夫_5.txt'
t = io.open(p, encoding='utf-8').read()
t = t.replace('雅尔塔在晨雾里 barely 看得见', '雅尔塔在晨雾里几乎看不见')
t = t.replace('凡是他 的假话', '凡是他自己的假话')
io.open(p, 'w', encoding='utf-8').write(t)

# ===== 毁灭 第十章 =====
t = io.open('译文/毁灭.txt', encoding='utf-8').read()
body = t[t.find('一　莫罗兹卡'):]
body = body.split('十　溃灭之始')[0].strip()
ch10 = io.open('译文/_毁灭_10.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一至十章，共十七章）\n\n')
zh = head + body + '\n\n' + ch10 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
if '十　溃灭之始' not in ru:
    ru = ru.rstrip() + '\n\n十　溃灭之始\n\n' + io.open('原文/ru/_razgrom_10.txt', encoding='utf-8').read().strip() + '\n'
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)

# ===== 契诃夫短篇选 五篇 =====
parts = []
for f in ('_契诃夫_1.txt', '_契诃夫_2.txt', '_契诃夫_3.txt', '_契诃夫_4a.txt', '_契诃夫_4b.txt', '_契诃夫_4c.txt', '_契诃夫_5.txt'):
    parts.append(io.open('译文/' + f, encoding='utf-8').read().strip())
head = ('契诃夫短篇选\n\n〔俄〕安东·契诃夫 著　Quiddre Read 译\n\n'
        '（五篇：变色龙、万卡、苦恼、套中人、带小狗的女人 · 1884—1899 年 · 据俄文原文自译）\n\n')
zh2 = head + '\n\n'.join(parts) + '\n'
io.open('译文/契诃夫短篇选.txt', 'w', encoding='utf-8').write(zh2)
io.open('译文/繁体/契诃夫短篇选.txt', 'w', encoding='utf-8').write(c.convert(zh2))

rux = io.open('原文/ru/契诃夫短篇选_ru.txt', encoding='utf-8').read()
if 'Дама с собачкой' not in rux:
    add = io.open('原文/ru/_dama_sob.txt', encoding='utf-8').read().strip()
    add = add.replace('ДАМА С СОБАЧКОЙ I', 'Дама с собачкой\n\nI', 1)
    rux = rux.rstrip() + '\n\n' + add + '\n'
    io.open('原文/ru/契诃夫短篇选_ru.txt', 'w', encoding='utf-8').write(rux)

d = json.load(io.open('译作.json', encoding='utf-8'))
for x in d['books']:
    if x['id'] == 'tr-razgrom':
        x['note'] = '1927 年首版，早于 1928，美国已进入公有领域。连载中：已译第一至十章（共十七章）。'
    if x['id'] == 'tr-chekhov':
        x['note'] = '五篇：变色龙、万卡、苦恼、套中人、带小狗的女人。作者 1904 年卒，作品早已进入公有领域。'
        x['orig_title'] = 'Хамелеон · Ванька · Тоска · Человек в футляре · Дама с собачкой'
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('毁灭', len(zh), '契诃夫', len(zh2))
