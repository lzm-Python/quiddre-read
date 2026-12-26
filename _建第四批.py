# -*- coding: utf-8 -*-
import io, os, re, opencc, json
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

# ===== 毁灭 第四章 =====
t = io.open('译文/毁灭.txt', encoding='utf-8').read()
body = t[t.find('一　莫罗兹卡'):]
body = body.split('四　一个人')[0].strip()
ch4 = io.open('译文/_毁灭_4.txt', encoding='utf-8').read().strip()
head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一至四章，共十七章）\n\n')
zh = head + body + '\n\n' + ch4 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
if '四　一个人' not in ru:
    seg = io.open('原文/ru/_razgrom_4.txt', encoding='utf-8').read()
    seg = re.sub(r"(?m)^\s*IV\.?\s*Один\s*$", "", seg)
    lines = [l.strip() for l in seg.split('\n') if l.strip()]
    ru = ru.rstrip() + '\n\n四　一个人\n\n' + '\n\n'.join(lines) + '\n'
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)

# ===== 芥川短篇选 四篇 =====
parts = [io.open(f'译文/_芥川_{i}.txt', encoding='utf-8').read().strip() for i in (1, 2, 3, 4)]
parts[3] = re.sub(r"(?m)^\s*[一二三四]\s*$\n?", "", parts[3]).replace('\n\n\n', '\n\n').strip()
head = ('芥川短篇选\n\n〔日〕芥川龙之介 著　Quiddre Read 译\n\n'
        '（四篇：罗生门、鼻、竹林中、蜘蛛之丝 · 1915—1922 年 · 据日文原文自译）\n\n')
zh2 = head + '\n\n'.join(parts) + '\n'
io.open('译文/芥川短篇选.txt', 'w', encoding='utf-8').write(zh2)
io.open('译文/繁体/芥川短篇选.txt', 'w', encoding='utf-8').write(c.convert(zh2))

names = [('羅生門', '羅生門'), ('鼻', '鼻'), ('藪の中', '藪の中'), ('蜘蛛の糸', '蜘蛛の糸')]
blocks = []
for f, tt in names:
    b = io.open(f'原文/ja/_{f}.txt', encoding='utf-8').read()
    if f == '蜘蛛の糸':
        b = io.open('原文/ja/_蜘蛛の糸.txt', encoding='utf-8').read()
    b = re.sub(r"(?m)^\s*[一二三四]\s*$", "", b)
    blocks.append(tt + '\n\n' + b.strip())
ru2 = '\n\n'.join(blocks) + '\n'
io.open('原文/ja/芥川短篇选_ja.txt', 'w', encoding='utf-8').write(ru2)

# ===== 元数据 =====
d = json.load(io.open('译作.json', encoding='utf-8'))
for b in d['books']:
    if b['id'] == 'tr-razgrom':
        b['note'] = '1927 年首版，早于 1928，美国已进入公有领域。连载中：已译第一至四章（共十七章）。'
    if b['id'] == 'tr-akutagawa':
        b['orig_title'] = '羅生門 · 鼻 · 藪の中 · 蜘蛛の糸'
        b['note'] = '四篇：罗生门、鼻、竹林中、蜘蛛之丝。作者 1927 年卒，日本著作权 1998 年即已届满。'
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('毁灭', len(zh), '芥川', len(zh2), '日文', len(ru2))
