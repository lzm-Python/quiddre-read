# -*- coding: utf-8 -*-
import io, re

ANCHORS = {
    135: ['\nFANTINE\n', 'FANTINE'],
    786: ['NOW, what I want is, Facts'],
    580: ['The first ray of light'],
    1727: ['\nBOOK I\n', '\nBOOK I.', 'BOOK I'],
    1080: ['It is a melancholy object'],
    844: ['\nACT I', 'FIRST ACT', 'ACT I'],
    521: ['I WAS born in the year 1632'],
    3207: ['NATURE (the art'],
    1497: ['I went down yesterday to the Piraeus'],
    599: [],
}

for gid, anchors in ANCHORS.items():
    path = f'英文/{gid}.txt'
    t = io.open(path, encoding='utf-8').read()
    if not anchors:
        print(gid, 'keep', len(t), t[:80].replace('\n', ' | '))
        continue
    pos = -1
    used = None
    for a in anchors:
        i = t.find(a)
        if i > 0:
            pos, used = i, a
            break
    if pos < 0:
        print(gid, 'NO ANCHOR, head =', t[:400].replace('\n', ' | '))
        continue
    t2 = t[pos:].lstrip('\n')
    io.open(path, 'w', encoding='utf-8', newline='\n').write(t2)
    print(gid, 'cut@', used, 'chars', len(re.sub(r'\s', '', t2)), 'HEAD=', t2[:100].replace('\n', ' | '))
