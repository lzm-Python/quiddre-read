import json, os, re, io

# 1) 1342 补回 CHAPTER I 标记
p = '英文/1342.txt'
t = open(p, encoding='utf-8').read()
if not t.lstrip().startswith('CHAPTER'):
    open(p, 'w', encoding='utf-8').write('CHAPTER I.\n\n' + t)
    print('1342 加回 CHAPTER I')

# 2) 重算英文条目字数
books = json.load(open('书目.json', encoding='utf-8'))
n = 0
for b in books:
    if b.get('cat') != '英文':
        continue
    gid = str(b['id']).replace('en-', '')
    fp = os.path.join('英文', gid + '.txt')
    if not os.path.exists(fp):
        print('missing', fp)
        continue
    txt = open(fp, encoding='utf-8', errors='replace').read()
    c = len(re.sub(r'\s', '', txt))
    if c != b.get('chars'):
        n += 1
    b['chars'] = c
json.dump(books, open('书目.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('updated', n, 'entries; total books', len(books))
