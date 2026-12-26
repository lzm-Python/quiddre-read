# -*- coding: utf-8 -*-
import io, re
t = io.open('原文/ru/_razgrom_full.txt', encoding='utf-8').read()
print(repr(t[194000:194400]))
print('---X---')
print(repr(t[211600:211900]))

h = io.open(r'C:\Users\ADMINI~1\AppData\Local\Temp\akutagawa.html', encoding='utf-8', errors='replace').read()
print('len', len(h))
for m in re.finditer(r'card(\d+)\.html"[^>]*>([^<]+)<', h):
    name = m.group(2)
    if '杜子春' in name or '地獄' in name or '地獄変' in name:
        print(m.group(1), name)
