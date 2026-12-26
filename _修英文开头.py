import os, re

D = '英文'
chg = []
for fn in sorted(os.listdir(D)):
    if not fn.endswith('.txt'):
        continue
    p = os.path.join(D, fn)
    t = open(p, encoding='utf-8', errors='replace').read()
    lines = t.split('\n')
    lim = int(len(lines) * 0.25)
    idx = None
    for i, l in enumerate(lines[:lim]):
        if re.match(r'^\s*(CHAPTER|Chapter|BOOK|Book|PART|Part)\s+(I|1)[\.\s]', l):
            idx = i
            break
    if idx is None or idx < 5:
        continue
    head = [x for x in lines[:idx] if x.strip()]
    if len(head) < 3:
        continue
    new = '\n'.join(lines[idx:]).lstrip('\n')
    open(p, 'w', encoding='utf-8').write(new)
    chg.append((fn, len(head), len(t), len(new)))

print('changed', len(chg))
for c in chg:
    print(c)
