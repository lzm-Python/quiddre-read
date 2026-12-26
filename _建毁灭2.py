# -*- coding: utf-8 -*-
import io, os, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

ch1 = io.open('译文/毁灭.txt', encoding='utf-8').read()
# 只取第一章正文（从“一　莫罗兹卡”开始）
i = ch1.find('一　莫罗兹卡')
body1 = ch1[i:].strip()
ch2 = io.open('译文/_毁灭_2.txt', encoding='utf-8').read().strip()

head = ('毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n'
        '（1927 年首版 · 连载：已译第一、二章，共十七章）\n\n')
zh = head + body1 + '\n\n' + ch2 + '\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(zh)

c = opencc.OpenCC('s2tw')
io.open('译文/繁体/毁灭.txt', 'w', encoding='utf-8').write(c.convert(zh))

# 俄文：第一章文件 + 第二章
ru1 = io.open('原文/ru/毁灭_ru.txt', encoding='utf-8').read()
s = io.open('原文/ru/_razgrom_full.txt', encoding='utf-8').read()
a = s.find('Сказать правду, спасенный')
b = s.find('изорвал его в клочки.', a)
ru2 = s[a:b + len('изорвал его в клочки.')]
if '二　梅奇克' not in ru1:
    ru = ru1.rstrip() + '\n\n二　梅奇克\n\n' + ru2.strip() + '\n'
    io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write(ru)
print('zh', len(zh), 'ru', len(ru1), 'ch2ru', len(ru2))
