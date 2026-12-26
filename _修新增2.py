import re

def cut_from(fn, needle, nth=1):
    p = '英文/%s.txt' % fn
    t = open(p, encoding='utf-8').read()
    idx = -1
    for _ in range(nth):
        idx = t.find(needle, idx + 1)
        if idx < 0:
            print('miss', fn, needle)
            return
    open(p, 'w', encoding='utf-8').write(t[idx:])
    print('ok', fn, '->', t[idx:idx + 60].replace('\n', '|'))

cut_from('74', 'CHAPTER I.', 2)
cut_from('2591', 'THE GOLDEN BIRD')
cut_from('145', 'Who that cares much', 1)
