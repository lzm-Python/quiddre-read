# -*- coding: utf-8 -*-
import re

ANCH = {
    244: 'IN THE YEAR 1878 I took my degree',
    108: 'It was in the spring of the year 1894',
    2814: 'There was no hope for him this time',
    121: 'No one who had ever seen Catherine Morland',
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
    print(gid, 'cut', i, '->', len(re.sub(r'\s', '', t2)), t2[:90].replace('\n', ' '))
