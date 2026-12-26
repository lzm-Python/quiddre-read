# -*- coding: utf-8 -*-
import io, re

# 于勒：截到 END OF THE PROJECT
p = '原文/fr/_我的叔叔于勒.txt'
s = io.open(p, encoding='utf-8').read()
i = s.find('*** END OF THE PROJECT GUTENBERG')
if i > 0:
    s = s[:i].rstrip() + '\n'
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('于勒 chars', len(s))
print('TAIL:', s[-260:].replace('\n', ' | '))

# 项链：去重复标题
p2 = '原文/fr/_项链.txt'
s2 = io.open(p2, encoding='utf-8').read()
lines = s2.split('\n')
if lines[0].strip() == 'LA PARURE' and lines[2].strip() == 'LA PARURE':
    lines = [lines[0]] + lines[3:]
s2 = '\n'.join(lines)
io.open(p2, 'w', encoding='utf-8', newline='\n').write(s2)
print('项链 chars', len(s2))
print('HEAD:', s2[:150].replace('\n', ' | '))
