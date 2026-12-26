# -*- coding: utf-8 -*-
import re

ANCH = {
    963: 'Thirty years ago, Marseilles lay burning in the sun',
    883: 'In these times of ours',
    967: 'There once lived, in a sequestered part of the county of Devonshire',
    82: 'In that pleasant district of merry England',
    8597: 'Anyone who has chanced to pass from the Bolhovsky district',
    1938: 'Though hundreds of thousands had done their best to disfigure',
}

for gid, a in ANCH.items():
    p = '英文/%d.txt' % gid
    t = open(p, encoding='utf-8').read()
    i = t.find(a)
    if i < 0:
        i = t.lower().find(a.lower())
    if i < 0:
        print('MISS', gid, a)
        continue
    t2 = t[i:]
    open(p, 'w', encoding='utf-8', newline='\n').write(t2)
    print(gid, 'cut', i, '->', len(re.sub(r'\s', '', t2)), '|', t2[:70].replace('\n', ' '))
