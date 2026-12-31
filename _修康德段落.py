# -*- coding: utf-8 -*-
import re

p = '英文/4280.txt'
t = open(p, encoding='utf-8').read()
out = []
for para in re.split(r'\n\s*\n', t):
    q = re.sub(r'[ \t]*\n[ \t]*', ' ', para).strip()
    q = re.sub(r'[ \t]+', ' ', q)
    if q:
        out.append(q)
t2 = '\n\n'.join(out)
open(p, 'w', encoding='utf-8', newline='\n').write(t2)
print('段落', len(out), '字符', len(re.sub(r'\s', '', t2)))
print(t2[:260].replace('\n', ' | '))
