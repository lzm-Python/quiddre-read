# -*- coding: utf-8 -*-
import io, os, json, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

p1 = io.open('译文/_鼻子_1.txt', encoding='utf-8').read().strip()
p2 = io.open('译文/_鼻子_2.txt', encoding='utf-8').read().strip()
head = '鼻子\n\n〔俄〕尼古拉·瓦西里耶维奇·果戈理 著　Quiddre Read 译\n\n（1836 年 · 据俄文原文自译 · 全文）\n\n'
zh = head + p1.split('\n', 1)[1].strip() + '\n\n' + p2 + '\n'
io.open('译文/鼻子.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/鼻子.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/_Нос.txt', encoding='utf-8').read()
io.open('原文/ru/鼻子_ru.txt', 'w', encoding='utf-8').write(ru.strip() + '\n')

d = json.load(io.open('译作.json', encoding='utf-8'))
if not any(x['id'] == 'tr-nos' for x in d['books']):
    d['books'].append({
        "id": "tr-nos",
        "title": "鼻子",
        "author": "〔俄〕尼古拉·瓦西里耶维奇·果戈理",
        "file": "译文/鼻子.txt",
        "file_hant": "译文/繁体/鼻子.txt",
        "orig": "原文/ru/鼻子_ru.txt",
        "orig_title": "Нос",
        "year": "1836",
        "cat": "译林",
        "note": "1836 年首刊于《现代人》第三期。作者 1852 年卒，作品早已进入公有领域。"
    })
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('鼻子', len(zh), '原文', len(ru))
