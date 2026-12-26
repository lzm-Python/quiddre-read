# -*- coding: utf-8 -*-
import io, os, json, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

b1 = io.open('译文/_狂人_1.txt', encoding='utf-8').read().strip()
b2 = io.open('译文/_狂人_2.txt', encoding='utf-8').read().strip()
b2 = b2.split('\n', 1)[1].strip()   # 去掉重复标题行
head = '狂人日记\n\n〔俄〕尼古拉·瓦西里耶维奇·果戈理 著　Quiddre Read 译\n\n（1835 年 · 据俄文原文自译 · 全文）\n\n'
zh = head + b1.split('\n', 1)[1].strip() + '\n\n' + b2 + '\n'
io.open('译文/狂人日记.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/狂人日记.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/_Записки.txt', encoding='utf-8').read()
i = ru.find('Впервые напечатано')
if i > 0:
    ru = ru[:i]
io.open('原文/ru/狂人日记_ru.txt', 'w', encoding='utf-8').write('ЗАПИСКИ СУМАСШЕДШЕГО\n\n' + ru.strip() + '\n')

d = json.load(io.open('译作.json', encoding='utf-8'))
if not any(x['id'] == 'tr-zapiski' for x in d['books']):
    d['books'].append({
        "id": "tr-zapiski",
        "title": "狂人日记",
        "author": "〔俄〕尼古拉·瓦西里耶维奇·果戈理",
        "file": "译文/狂人日记.txt",
        "file_hant": "译文/繁体/狂人日记.txt",
        "orig": "原文/ru/狂人日记_ru.txt",
        "orig_title": "Записки сумасшедшего",
        "year": "1835",
        "cat": "译林",
        "note": "1835 年首刊于《小品集》第二部，原题《疯人笔记摘抄》。作者 1852 年卒，作品早已进入公有领域。"
    })
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('狂人日记', len(zh), '原文', len(ru))
