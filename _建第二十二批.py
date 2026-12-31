# -*- coding: utf-8 -*-
import io, os, json, opencc, re
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

zh_src = io.open('译文/_地狱变.txt', encoding='utf-8').read().strip()
lines = zh_src.split('\n')
title = lines[0].strip()
body = '\n'.join(lines[1:]).strip()
head = title + '\n\n〔日〕芥川龙之介 著　Quiddre Read 译\n\n（1918 年 · 据日文原文自译 · 全文二十章）\n\n'
zh = head + body + '\n'
io.open('译文/地狱变.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/地狱变.txt', 'w', encoding='utf-8').write(c.convert(zh))

ja = io.open('原文/ja/_地獄変.txt', encoding='utf-8').read()
# 去掉底本等尾部说明
for kw in ['底本', '入力', '校正']:
    i = ja.find(kw)
    if i > 1000:
        ja = ja[:i]
ja = ja.strip() + '\n'
io.open('原文/ja/地狱变_ja.txt', 'w', encoding='utf-8').write(ja)

d = json.load(io.open('译作.json', encoding='utf-8'))
if not any(x['id'] == 'tr-jigoku' for x in d['books']):
    d['books'].append({
        "id": "tr-jigoku",
        "title": "地狱变",
        "author": "〔日〕芥川龙之介",
        "file": "译文/地狱变.txt",
        "file_hant": "译文/繁体/地狱变.txt",
        "orig": "原文/ja/地狱变_ja.txt",
        "orig_title": "地獄変",
        "year": "1918",
        "cat": "译林",
        "note": "1918 年连载于《大阪每日新闻》。作者 1927 年卒，作品早已进入公有领域。全二十章。"
    })
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('地狱变', len(zh), '原文', len(ja))
