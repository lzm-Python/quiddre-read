# -*- coding: utf-8 -*-
import io
t = io.open('译文/_莫泊桑_4.txt', encoding='utf-8').read()
for i, ln in enumerate(t.split('\n'), 1):
    a, b = ln.count('“'), ln.count('”')
    if a != b:
        print(i, a, b, ln[:80])
