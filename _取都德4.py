# -*- coding: utf-8 -*-
import io, re
t = io.open(r'C:\Users\ADMINI~1\AppData\Local\Temp\pg11770.txt', encoding='utf-8', errors='replace').read()
idx = [m.start() for m in re.finditer(r'(?i)SECRET DE MA[ÎI]TRE CORNILLE', t)]
print(idx)
s = idx[-1]
e = t.lower().find('chèvre de m. seguin', s)
print('e', e)
seg = t[s:e]
lines = [ln.rstrip() for ln in seg.split('\n')]
# 合并硬折行：空行分段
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
io.open('原文/fr/_Le_Secret_de_maitre_Cornille.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body))
print(body[:600])
print('...TAIL...')
print(body[-300:])
