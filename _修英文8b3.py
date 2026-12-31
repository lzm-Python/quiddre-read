# -*- coding: utf-8 -*-
import io, re

# 521 回退到 "I WAS born"
t = io.open('英文/521.txt', encoding='utf-8').read()
m = re.search(r'I\s+WAS\s+born', t)
if m:
    t = t[m.start():]
    io.open('英文/521.txt', 'w', encoding='utf-8', newline='\n').write(t)
print('521', t[:90].replace('\n', ' | '))

# 3207 回退到 "NATURE (the art"
t = io.open('英文/3207.txt', encoding='utf-8').read()
i = t.find('NATURE (the art')
if i > 0:
    t = t[i:]
    io.open('英文/3207.txt', 'w', encoding='utf-8', newline='\n').write(t)
print('3207', t[:130].replace('\n', ' | '))

# 135 查看首句附近
t = io.open('英文/135.txt', encoding='utf-8').read()
print('135 head:', repr(t[:320]))
