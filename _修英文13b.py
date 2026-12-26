# -*- coding: utf-8 -*-
import re

CUT = {4363: 1143, 4280: 3321, 1128: 3705}
for gid, i in CUT.items():
    p = '英文/%d.txt' % gid
    t = open(p, encoding='utf-8').read()
    t2 = t[i:]
    open(p, 'w', encoding='utf-8', newline='\n').write(t2)
    print(gid, '->', len(re.sub(r'\s', '', t2)), '|', t2[:150].replace('\n', ' | '))
