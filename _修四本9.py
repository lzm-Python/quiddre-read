import json, re

FIX = [('766', 'I AM BORN'), ('62', 'CHAPTER I'), ('160', 'A green and yellow parrot'), ('2852', 'Mr. Sherlock Holmes')]
books = json.load(open('书目.json', encoding='utf-8'))
byid = {b['id']: b for b in books}
for fn, needle in FIX:
    p = '英文/%s.txt' % fn
    t = open(p, encoding='utf-8').read()
    i = t.find(needle)
    if i < 0:
        print('miss', fn)
        continue
    t = t[i:]
    open(p, 'w', encoding='utf-8').write(t)
    c = len(re.sub(r'\s', '', t))
    b = byid.get('en-' + fn)
    if b:
        b['chars'] = c
        b['parts'][0]['chars'] = c
    print('ok', fn, '|', t[:60].replace('\n', '|'))
json.dump(books, open('书目.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('saved')
