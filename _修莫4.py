# -*- coding: utf-8 -*-
import io
p = '译文/_莫泊桑_4.txt'
t = io.open(p, encoding='utf-8').read()
t = t.replace('一座烟的 mountain', '一座烟山')
t = t.replace('一条鲍鱼（一种小河鱼）', '一条鮈鱼（一种小河鱼）')
t = t.replace('鲍鱼', '鮈鱼')
io.open(p, 'w', encoding='utf-8').write(t)
print(len(t), t.count('“'), t.count('”'), 'mountain' in t, '鲍' in t)
