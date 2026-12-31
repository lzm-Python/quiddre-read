# -*- coding: utf-8 -*-
import io, re
s = io.open('原文/fr/_我的叔叔于勒.txt', encoding='utf-8').read()
print('len', len(s))
for m in re.finditer(r'^[A-ZÉÈÀÇ\'’\- ]{5,60}$', s, re.M):
    g = m.group(0).strip()
    if len(g) > 5:
        print(m.start(), repr(g))
