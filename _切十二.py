# -*- coding: utf-8 -*-
import io, re
t = io.open('原文/ru/_razgrom_full.txt', encoding='utf-8').read()
s = t.find('Пути-дороги', 240000)
print('s', s)
seg = t[s:]
seg = re.sub(r'(?m)^\s*XII\.\s*Пути-дороги\s*$', '', seg)
e = seg.find('XIII')
print('e', e)
seg = seg[:e]
seg = seg.replace('\xa0', ' ')
paras = [p.strip() for p in re.split(r'\n\s*\n', seg) if p.strip()]
body = '\n\n'.join(paras)
io.open('原文/ru/_razgrom_12.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body))
print(body[:300])
