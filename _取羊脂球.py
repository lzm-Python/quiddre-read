# -*- coding: utf-8 -*-
import io, re
t = io.open(r'C:\Users\ADMINI~1\AppData\Local\Temp\pg10746.txt', encoding='utf-8', errors='replace').read()
s = t.find('Pendant plusieurs jours de suite des lambeau')
e = t.find('L\'ÉPAVE', s)
print(s, e)
seg = t[s:e]
lines = [ln.rstrip() for ln in seg.split('\n')]
paras, cur = [], []
for ln in lines:
    if ln.strip() == '':
        if cur:
            paras.append(' '.join(cur)); cur = []
    else:
        cur.append(ln.strip())
if cur:
    paras.append(' '.join(cur))
body = '\n\n'.join(p for p in paras if p)
io.open('原文/fr/_Boule_de_Suif.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body), len(paras))
print(body[:400])
print('TAIL', body[-250:])
