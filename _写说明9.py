# -*- coding: utf-8 -*-
import io, json
d = json.load(io.open('书目.json', encoding='utf-8'))
bs = d['books'] if isinstance(d, dict) else d
n = len(bs)
y = [b for b in bs if b.get('cat') == '译林']
msg = ('Quiddre Read：%d 部；毁灭续译第九章《梅奇克在队里》；芥川短篇选补《杜子春》' % n)
io.open('提交说明.txt', 'w', encoding='utf-8').write(msg)
print(msg, '| 译林', len(y))
for b in bs:
    if b.get('source') == '自译':
        print(b['id'], b['chars'])
