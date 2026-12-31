# -*- coding: utf-8 -*-
import io, re
s = io.open('原文/fr/_我的叔叔于勒.txt', encoding='utf-8').read()
pat = re.compile(r'^[A-ZÉÈÀÇ\'’\- .]{6,60}$', re.M)
for m in pat.finditer(s):
    g = m.group(0).strip()
    if g and len(g) > 5 and g[0].isalpha():
        print(m.start(), repr(g))
