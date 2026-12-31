# -*- coding: utf-8 -*-
import re, io
t = open(r'C:\Users\ADMINI~1\AppData\Local\Temp\chehov10.shtml', 'rb').read().decode('cp1251', errors='replace')
s = t.find('<B>КРЫЖОВНИК</B>', 100000)
s = t.find('<DD>', s)
e = t.find('Примечания', s)
seg = t[s:e]
seg = re.sub(r'<DD>', '\n\n', seg)
seg = re.sub(r'<[^>]+>', '', seg)
seg = seg.replace('\r', '')
seg = seg.replace('\xa0', ' ')
seg = seg.replace('&nbsp;', ' ')
paras = [re.sub(r'\s+', ' ', p).strip() for p in seg.split('\n')]
paras = [p for p in paras if p]
body = '\n\n'.join(paras)
io.open('原文/ru/_kryzhovnik.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body))
print(body[:500])
print('...TAIL...')
print(body[-400:])
