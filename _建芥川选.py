# -*- coding: utf-8 -*-
import io, os, opencc, json
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

parts = [io.open(f'译文/_芥川_{i}.txt', encoding='utf-8').read().strip() for i in (1, 2, 3)]
head = ('芥川短篇选\n\n〔日〕芥川龙之介 著　Quiddre Read 译\n\n'
        '（三篇：罗生门、鼻、竹林中 · 1915—1922 年 · 据日文原文自译）\n\n')
zh = head + '\n\n'.join(parts) + '\n'
io.open('译文/芥川短篇选.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/芥川短篇选.txt', 'w', encoding='utf-8').write(c.convert(zh))

j = [io.open(f'原文/ja/_{n}.txt', encoding='utf-8').read().strip() for n in ('羅生門', '鼻', '藪の中')]
titles = ['羅生門', '鼻', '藪の中']
ru = '\n\n'.join(t + '\n\n' + b for t, b in zip(titles, j)) + '\n'
io.open('原文/ja/芥川短篇选_ja.txt', 'w', encoding='utf-8').write(ru)

for f in ('译文/罗生门.txt', '译文/繁体/罗生门.txt', '原文/ja/罗生门_ja.txt'):
    if os.path.exists(f):
        os.remove(f)

d = json.load(io.open('译作.json', encoding='utf-8'))
d['books'] = [b for b in d['books'] if b['id'] != 'tr-rashomon']
d['books'].append({
    "id": "tr-akutagawa", "title": "芥川短篇选", "author": "〔日〕芥川龙之介", "cat": "译林",
    "file": "译文/芥川短篇选.txt", "file_hant": "译文/繁体/芥川短篇选.txt",
    "orig": "原文/ja/芥川短篇选_ja.txt", "orig_title": "羅生門 · 鼻 · 藪の中",
    "year": "1915—1922",
    "note": "三篇：罗生门、鼻、竹林中。作者 1927 年卒，日本著作权 1998 年即已届满。"})
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('中文', len(zh), '日文', len(ru), '条目', len(d['books']))
