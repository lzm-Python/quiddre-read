# -*- coding: utf-8 -*-
import io, json
d = json.load(io.open('书目.json', encoding='utf-8'))
bs = d['books'] if isinstance(d, dict) else d
n = len(bs)
msg = ('Quiddre Read：%d 部；毁灭续译第十章《溃灭之始》；契诃夫短篇选补《带小狗的女人》' % n)
io.open('提交说明.txt', 'w', encoding='utf-8').write(msg)
print(msg)
for b in bs:
    if b.get('source') == '自译' and b['id'] in ('tr-razgrom', 'tr-chekhov'):
        print(b['id'], b['chars'])
