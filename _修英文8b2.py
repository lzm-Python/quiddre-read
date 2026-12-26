# -*- coding: utf-8 -*-
import io, re

TASKS = {
    135: ['In 1815, M. Charles', 'was Bishop of D'],
    844: ['Did you hear what I was playing', 'Morning-room in Algernon'],
    521: ['born in the year 1632', 'I was born in the year'],
    3207: ['whereby God hath made', 'OF SENSE', 'OF MAN'],
}

for gid, anchors in TASKS.items():
    path = f'英文/{gid}.txt'
    t = io.open(path, encoding='utf-8').read()
    hit = None
    for a in anchors:
        m = re.search(re.escape(a), t, re.I)
        if m:
            hit = m.start()
            break
    if hit is None:
        print(gid, 'FAIL head=', t[:300].replace('\n', ' | '))
        continue
    t2 = t[hit:].lstrip('\n')
    io.open(path, 'w', encoding='utf-8', newline='\n').write(t2)
    print(gid, 'chars', len(re.sub(r'\s', '', t2)), 'HEAD=', t2[:110].replace('\n', ' | '))
