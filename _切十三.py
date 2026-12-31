# -*- coding: utf-8 -*-
import io, re
t = io.open('原文/ru/_razgrom_full.txt', encoding='utf-8').read()
s = 272767
seg = t[s:294863]
seg = seg.replace('\xa0', ' ')
seg = re.sub(r'(?m)^\s*XIII\.\s*(.+)$', r'@@TITLE@@\1', seg)
print(seg[:200])
paras = [p.strip() for p in re.split(r'\n\s*\n', seg) if p.strip()]
body = '\n\n'.join(paras)
io.open('原文/ru/_razgrom_13.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body))
print(body[:300])
print('TAIL', body[-200:])
