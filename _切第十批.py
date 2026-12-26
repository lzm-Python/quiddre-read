# -*- coding: utf-8 -*-
import io, re
t = io.open('原文/ru/_razgrom_full.txt', encoding='utf-8').read()
print(repr(t[211600:212100]))
print('---XI---')
print(repr(t[231300:231600]))
s = t[211770:231470]
s = s.replace('\xa0', ' ')
s = re.sub(r'(?m)^\s*X\.?\s*Начало разгрома\s*$', '', s)
s = re.sub(r'\n{3,}', '\n\n', s).strip()
io.open('原文/ru/_razgrom_10.txt', 'w', encoding='utf-8').write(s + '\n')
print('ch10', len(s))
