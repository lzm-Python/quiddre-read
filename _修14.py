# -*- coding: utf-8 -*-
import io
p = '译文/_毁灭_14.txt'
t = io.open(p, encoding='utf-8').read()
t = t.replace('没人说我。——巴克拉诺夫沉下脸。', '没人说我。”巴克拉诺夫沉下脸。')
t = t.replace('。——巴克拉诺夫', '。”巴克拉诺夫')
io.open(p, 'w', encoding='utf-8').write(t)
print(len(t))
print('——巴克拉诺夫' in t, '。”巴克拉诺夫' in t)
