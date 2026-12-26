import os, re

CH = re.compile(r'(CHAPTER|Chapter)\s*[IVXLC\d]')
ACT = re.compile(r'\bACT\s+[IVX]+')
ROM = re.compile(r'\b[IVXLC]{1,7}\.\s')
CIR = re.compile(r'^CIRCA')

def is_toc(p):
    if len(p) > 3000:
        return False
    if p.startswith('CONTENTS') or 'CONTENTS:' in p[:200]:
        return True
    if len(CH.findall(p)) >= 2:
        return True
    if len(ACT.findall(p)) >= 2:
        return True
    if len(ROM.findall(p)) >= 3 and not p.rstrip().endswith('.'):
        return True
    if len(p) > 120 and '.' not in p:
        return True
    return False

for f in sorted(x for x in os.listdir('英文') if x.endswith('.txt')):
    p = os.path.join('英文', f)
    t = open(p, encoding='utf-8').read()
    paras = t.split('\n\n')
    k = 0
    while k < min(8, len(paras)) and is_toc(paras[k].strip()):
        k += 1
    if k:
        new = '\n\n'.join(paras[k:]).lstrip('\n')
        open(p, 'w', encoding='utf-8').write(new)
        print('trim', f, 'drop', k, '| now:', new[:60].replace('\n', '|'))

# 查拉图斯特拉：定位正文首段
p = '英文/1998.txt'
t = open(p, encoding='utf-8').read()
m = re.search(r'when zarathustra was thirty years old', t, re.I)
if m:
    t = t[m.start():]
    open(p, 'w', encoding='utf-8').write(t)
    print('1998 ->', t[:60].replace('\n', '|'))
