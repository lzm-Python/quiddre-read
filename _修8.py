# -*- coding: utf-8 -*-
import io
p = '译文/_毁灭_8.txt'
t = io.open(p, encoding='utf-8').read()
a = '“快起来！河那边打枪呢！……稀疏的单发一枪接一枪，间隔几乎均匀。'
b = '“快起来！河那边打枪呢！……”稀疏的单发一枪接一枪，间隔几乎均匀。'
t = t.replace(a, b)
c = '于是他更难受了：他没辜负指挥员的信任这一点，反倒没能做别人的榜样。'
d = '于是他更难受了：他明白自己没有对得起指挥员的信任，没能成为别人的榜样。'
t = t.replace(c, d)
io.open(p, 'w', encoding='utf-8').write(t)
print(len(t), t.count('“'), t.count('”'))
