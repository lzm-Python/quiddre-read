# -*- coding: utf-8 -*-
import re

ANCH = {
    969: 'You must go back with me to the autumn of 1827',
    767: 'All true histories contain instruction',
    4363: 'The will to truth which will still tempt us',
    4280: 'There can be no doubt that all our knowledge begins with experience',
    245: 'Mississippi is well worth reading about',
    1837: 'In the ancient city of London',
    1128: 'SCENE',
    86: 'It was in Warwick Castle',
}

REG = {
    1787: r'\nACT\s+I\b',
    1514: r'\nACT\s+I\b',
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

for gid, rgx in REG.items():
    p = '英文/%d.txt' % gid
    t = open(p, encoding='utf-8').read()
    m = re.search(rgx, t)
    if not m:
        print('MISS', gid, rgx)
        continue
    t2 = t[m.start():]
    open(p, 'w', encoding='utf-8', newline='\n').write(t2)
    print(gid, 'cut', m.start(), '->', len(re.sub(r'\s', '', t2)), '|', t2[:70].replace('\n', ' '))
