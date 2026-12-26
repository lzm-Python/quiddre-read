# -*- coding: utf-8 -*-
import re, io
t = open(r'C:\Users\ADMINI~1\AppData\Local\Temp\chehov10.shtml', 'rb').read().decode('cp1251', errors='replace')
s = t.find('<B>КРЫЖОВНИК</B>', 100000)
s = t.find('<DD>', s)
e = t.find('Примечания', s)
seg = t[s:e]
seg = re.sub(r'<DD>', '\n@@\n', seg)
seg = re.sub(r'<[^>]+>', '', seg)
seg = seg.replace('\r', '').replace('\xa0', ' ').replace('&nbsp;', ' ')
paras = []
for chunk in seg.split('@@'):
    p = re.sub(r'\s+', ' ', chunk).strip()
    if p:
        paras.append(p)
body = '\n\n'.join(paras)
io.open('原文/ru/_kryzhovnik.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body), len(paras))
print(body[:600])
