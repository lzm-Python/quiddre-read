# -*- coding: utf-8 -*-
import io, os, json, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

a = io.open('译文/_外套_a.txt', encoding='utf-8').read().strip()
b = io.open('译文/_外套_b.txt', encoding='utf-8').read().strip()
zh = a + '\n\n' + b + '\n'
io.open('译文/外套.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/外套.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/_Шинель.txt', encoding='utf-8').read()
i = ru.find('Впервые напечатано')
if i > 0:
    ru = ru[:i]
io.open('原文/ru/外套_ru.txt', 'w', encoding='utf-8').write('ШИНЕЛЬ\n\n' + ru.strip() + '\n')

d = json.load(io.open('译作.json', encoding='utf-8'))
if not any(x['id'] == 'tr-shinel' for x in d['books']):
    d['books'].append({
        "id": "tr-shinel",
        "title": "外套",
        "author": "〔俄〕尼古拉·果戈理",
        "file": "译文/外套.txt",
        "file_hant": "译文/繁体/外套.txt",
        "orig": "原文/ru/外套_ru.txt",
        "orig_title": "Шинель",
        "year": "1842",
        "cat": "译林",
        "note": "1842 年收入《彼得堡故事集》。作者 1852 年卒，作品早已进入公有领域。"
    })
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('外套', len(zh), '原文', len(ru))
