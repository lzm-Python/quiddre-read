# -*- coding: utf-8 -*-
import io, re
t = io.open('原文/ru/_razgrom_full.txt', encoding='utf-8').read()
print(repr(t[231300:231700]))
print('---XII---')
print(repr(t[249500:249800]))
s = t[231470:249694]
s = s.replace('\xa0', ' ')
s = re.sub(r'(?m)^\s*XI\.?\s*Страда\s*$', '', s)
s = re.sub(r'\n{3,}', '\n\n', s).strip()
io.open('原文/ru/_razgrom_11.txt', 'w', encoding='utf-8').write(s + '\n')
print('ch11', len(s))
