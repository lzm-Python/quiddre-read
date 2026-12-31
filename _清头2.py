import os, re

def is_toc_para(p):
    s = p.strip()
    if not s:
        return True
    if re.match(r'^(CHAPTER|Chapter|ACT|Scene)\s+[IVXLC0-9]+[\.\s]', s) and not re.search(r'[.!?”"]$', s):
        return True
    letters = [c for c in s if c.isalpha()]
    if letters:
        up = sum(1 for c in letters if c.isupper()) / len(letters)
        if up > 0.8 and '.' not in s and len(s) < 200:
            return True
    if s.startswith('CONTENTS') or s.startswith('Table of Contents'):
        return True
    return False

for f in sorted(x for x in os.listdir('英文') if x.endswith('.txt')):
    p = os.path.join('英文', f)
    t = open(p, encoding='utf-8').read()
    paras = t.split('\n\n')
    k = 0
    while k < min(80, len(paras)) and is_toc_para(paras[k]):
        k += 1
    if k:
        new = '\n\n'.join(paras[k:]).lstrip('\n')
        open(p, 'w', encoding='utf-8').write(new)
        print('drop', k, f, '|', new[:60].replace('\n', '|'))
print('done')
