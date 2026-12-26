# -*- coding: utf-8 -*-
import io, os, re, opencc
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

parts = [io.open(f'译文/_契诃夫_{n}.txt', encoding='utf-8').read().strip()
         for n in ('1', '2', '3', '4a', '4b', '4c')]
parts = parts[:3] + [parts[3] + '\n\n' + parts[4] + '\n\n' + parts[5]]
parts[1] = parts[1].replace('亲爱的爷爷 来吧', '亲爱的爷爷来吧')
head = ('契诃夫短篇选\n\n〔俄〕安东·契诃夫 著　Quiddre Read 译\n\n'
        '（四篇：变色龙、万卡、苦恼、套中人 · 1884—1898 年首版）\n\n')
zh = head + '\n\n'.join(parts) + '\n'
io.open('译文/契诃夫短篇选.txt', 'w', encoding='utf-8').write(zh)

def cut(name, start, endmark='ПРИМЕЧАНИЯ'):
    t = io.open(f'原文/ru/_{name}.txt', encoding='utf-8').read()
    i = t.find(start)
    j = t.find(endmark, i)
    return t[i:j if j > 0 else len(t)].strip()

ru = ('ХАМЕЛЕОН\n\n' + cut('hameleon', 'Через базарную площадь') +
      '\n\nВАНЬКА\n\n' + cut('vanka', 'Ванька Жуков, девятилетний') +
      '\n\nТОСКА\n\n' + cut('toska', 'Кому повем печаль мою') +
      '\n\nЧЕЛОВЕК В ФУТЛЯРЕ\n\n' + cut('futlyar', 'На самом краю'))
io.open('原文/ru/契诃夫短篇选_ru.txt', 'w', encoding='utf-8').write(ru + '\n')

c = opencc.OpenCC('s2tw')
io.open('译文/繁体/契诃夫短篇选.txt', 'w', encoding='utf-8').write(c.convert(zh))
print('zh', len(zh), 'ru', len(ru))
