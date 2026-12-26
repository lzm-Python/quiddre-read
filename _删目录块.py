import os, re

def dirblock(lines):
    j = 0
    while j < len(lines):
        s = lines[j].strip()
        if s == '':
            j += 1
            continue
        if len(s) < 60 and not re.search(r'[.!?。！？]$', s):
            j += 1
            continue
        break
    return j

for f in sorted(x for x in os.listdir('英文') if x.endswith('.txt')):
    p = os.path.join('英文', f)
    t = open(p, encoding='utf-8', errors='replace').read()
    lines = t.split('\n')
    j = dirblock(lines)
    if j >= 8:
        new = '\n'.join(lines[j:]).lstrip('\n')
        open(p, 'w', encoding='utf-8').write(new)
        print('trim', f, len(t), '->', len(new))
print('done')
