import json, re

def cut(fn, needle):
    p = '英文/%s.txt' % fn
    t = open(p, encoding='utf-8').read()
    i = t.find(needle)
    if i < 0:
        print('miss', fn)
        return 0
    t = t[i:]
    open(p, 'w', encoding='utf-8').write(t)
    print('ok', fn, '|', t[:60].replace('\n', '|'))
    return len(re.sub(r'\s', '', t))

books = json.load(open('书目.json', encoding='utf-8'))
byid = {b['id']: b for b in books}
for fn, needle in [('1232', 'CHAPTER I.'), ('996', 'In a village of La Mancha'), ('16', 'All children, except one, grow up')]:
    c = cut(fn, needle)
    b = byid.get('en-' + fn)
    if b and c:
        b['chars'] = c
        b['parts'][0]['chars'] = c
json.dump(books, open('书目.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok')
