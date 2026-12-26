import re

def cut(fn, needle, nth=1):
    p = '英文/%s.txt' % fn
    t = open(p, encoding='utf-8').read()
    idx = -1
    for _ in range(nth):
        idx = t.find(needle, idx + 1)
        if idx < 0:
            print('miss', fn, needle)
            return
    t = t[idx:]
    open(p, 'w', encoding='utf-8').write(t)
    print('cut', fn, '->', t[:70].replace('\n', '|'))

cut('16', 'Chapter I. PETER BREAKS THROUGH', 2)
cut('1998', 'WHEN Zarathustra was thirty years old')
cut('2542', 'A room furnished comfortably')

import os
for f in ['2591', '120', '1023', '12', '43', '74', '76', '219']:
    t = open('英文/%s.txt' % f, encoding='utf-8').read()
    print('==', f, t[:80].replace('\n', '|'))
