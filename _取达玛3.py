# -*- coding: utf-8 -*-
import io, re
raw = open(r'C:\Users\ADMINI~1\AppData\Local\Temp\chehov_t10.html', 'rb').read()
h = raw.decode('cp1251', errors='replace')
key = 'появилось новое лицо'
i = h.find(key)
print('key at', i)
# 向前找到标题处
st = h.rfind('Дама с собачкой', 0, i)
print('start', st)
seg = h[st:]
# 结束：下一篇小说《В овраге》标题（在正文之后，通常带 <h2 或 单独行）
m = re.search(r'В овраге\s*<', seg[100000:])
print('m', m)
end = 100000 + m.start() if m else len(seg)
body = seg[:end]
body = re.sub(r'<br\s*/?>', '\n', body)
body = re.sub(r'<[^>]+>', '', body)
for a, b in (('&nbsp;', ' '), ('&quot;', '"'), ('&laquo;', '«'), ('&raquo;', '»'), ('&mdash;', '—'), ('&hellip;', '…'), ('&copy;', '')):
    body = body.replace(a, b)
body = re.sub(r'\n{3,}', '\n\n', body).strip()
io.open('原文/ru/_dama_sob.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body))
print(body[:300])
print('...TAIL...')
print(body[-400:])
