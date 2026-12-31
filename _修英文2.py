import re, os

def clean_common(t):
    out = []
    for l in t.split('\n'):
        s = l.strip()
        if s.startswith('[Illustration'):
            continue
        if s in (']', '[', '] ]', '[]'):
            continue
        out.append(l)
    return '\n'.join(out)

for f in sorted(x for x in os.listdir('英文') if x.endswith('.txt')):
    p = os.path.join('英文', f)
    t0 = open(p, encoding='utf-8', errors='replace').read()
    t = clean_common(t0)
    if f == '1342.txt':
        k = t.find('It is a truth universally acknowledged')
        if k > 0:
            j = t.rfind('\n\n', 0, k)
            t = t[j + 2:] if j > 0 else t[k:]
    if f == '2701.txt':
        key = 'CHAPTER 1. Loomings.'
        a = t.find(key)
        b = t.find(key, a + 1) if a >= 0 else -1
        if a >= 0 and b > 0:
            t = t[b:]
    if t != t0:
        open(p, 'w', encoding='utf-8').write(t)
        print('fixed', f, len(t0), '->', len(t))
print('done')
