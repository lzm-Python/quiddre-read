# -*- coding: utf-8 -*-
import io, os, json, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
c = opencc.OpenCC('s2tw')

parts = []
for n in (1, 2, 3):
    t = io.open('译文/_黑桃_%d.txt' % n, encoding='utf-8').read().strip()
    t = t.split('\n', 1)[1].strip() if n == 1 else t
    parts.append(t)
head = '黑桃皇后\n\n〔俄〕亚历山大·谢尔盖耶维奇·普希金 著　Quiddre Read 译\n\n（1834 年 · 据俄文原文自译 · 全文）\n\n'
zh = head + '\n\n'.join(parts) + '\n'
io.open('译文/黑桃皇后.txt', 'w', encoding='utf-8').write(zh)
io.open('译文/繁体/黑桃皇后.txt', 'w', encoding='utf-8').write(c.convert(zh))

ru = io.open('原文/ru/_Пиковая.txt', encoding='utf-8').read()
i = ru.find('Примечания')
if i > 0:
    ru = ru[:i]
io.open('原文/ru/黑桃皇后_ru.txt', 'w', encoding='utf-8').write(ru.strip() + '\n')

d = json.load(io.open('译作.json', encoding='utf-8'))
if not any(x['id'] == 'tr-pique' for x in d['books']):
    d['books'].append({
        "id": "tr-pique",
        "title": "黑桃皇后",
        "author": "〔俄〕亚历山大·谢尔盖耶维奇·普希金",
        "file": "译文/黑桃皇后.txt",
        "file_hant": "译文/繁体/黑桃皇后.txt",
        "orig": "原文/ru/黑桃皇后_ru.txt",
        "orig_title": "Пиковая дама",
        "year": "1834",
        "cat": "译林",
        "note": "1834 年首刊于《读书文库》第二卷。作者 1837 年卒，作品早已进入公有领域。"
    })
io.open('译作.json', 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1))
print('黑桃皇后', len(zh), '原文', len(ru))
