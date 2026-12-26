# -*- coding: utf-8 -*-
import io, os, re, json, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

# 清理第八章残留英文
for p, a, b in [('译文/_毁灭_9.txt', '他只 barely 用嘴唇碰了碰她', '他只轻轻用嘴唇碰了碰她')]:
    t = io.open(p, encoding='utf-8').read()
    io.open(p, 'w', encoding='utf-8').write(t.replace(a, b))

# 杜子春：去掉开头独立标题行，加序号标题
t5 = io.open('译文/_芥川_5.txt', encoding='utf-8').read().strip()
t5 = t5.replace('杜子春\n\n一\n', '一\n', 1)
if t5.startswith('杜子春'):
    t5 = t5[len('杜子春'):].lstrip()
t5 = '五　杜子春（1920）\n\n' + t5
io.open('译文/_芥川_5.txt', 'w', encoding='utf-8').write(t5 + '\n')

# ===== 毁灭 第九章 =====
t = io.open('译文/毁灭.txt', encoding='utf-8').read()
body = t[t.find('一　莫罗兹卡'):]
body = body.split('九　梅奇克在队里')[0].strip()
ch9 = io.open('译文/_毁灭_9.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一至九章，共十七章）\n\n')
zh = head + body + '\n\n' + ch9 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
if '九　梅奇克在队里' not in ru:
    ru = ru.rstrip() + '\n\n九　梅奇克在队里\n\n' + io.open('原文/ru/_razgrom_9.txt', encoding='utf-8').read().strip() + '\n'
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)

# ===== 芥川短篇选 五篇 =====
parts = []
for i in (1, 2, 3, 4, 5):
    parts.append(io.open('译文/_芥川_%d.txt' % i, encoding='utf-8').read().strip())
head = ('芥川短篇选\n\n〔日〕芥川龙之介 著　Quiddre Read 译\n\n'
        '（五篇：罗生门、鼻、竹林中、蜘蛛之丝、杜子春 · 1915—1922 年 · 据日文原文自译）\n\n')
zh2 = head + '\n\n'.join(parts) + '\n'
io.open('译文/芥川短篇选.txt', 'w', encoding='utf-8').write(zh2)
io.open('译文/繁体/芥川短篇选.txt', 'w', encoding='utf-8').write(c.convert(zh2))

ja = io.open('原文/ja/芥川短篇选_ja.txt', encoding='utf-8').read()
if '杜子春' not in ja:
    add = io.open('原文/ja/_杜子春.txt', encoding='utf-8').read().strip()
    ja = ja.rstrip() + '\n\n杜子春\n\n' + add + '\n'
    io.open('原文/ja/芥川短篇选_ja.txt', 'w', encoding='utf-8').write(ja)

d = json.load(io.open('译作.json', encoding='utf-8'))
for x in d['books']:
    if x['id'] == 'tr-razgrom':
        x['note'] = '1927 年首版，早于 1928，美国已进入公有领域。连载中：已译第一至九章（共十七章）。'
    if x['id'] == 'tr-akutagawa':
        x['orig_title'] = '羅生門 · 鼻 · 藪の中 · 蜘蛛の糸 · 杜子春'
        x['note'] = '五篇：罗生门、鼻、竹林中、蜘蛛之丝、杜子春。作者 1927 年卒，日本著作权 1998 年前后届满，公版。'
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('毁灭', len(zh), '芥川', len(zh2))
