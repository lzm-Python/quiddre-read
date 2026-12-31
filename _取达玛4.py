# -*- coding: utf-8 -*-
import io, re
raw = open(r'C:\Users\ADMINI~1\AppData\Local\Temp\chehov_t10.html', 'rb').read()
h = raw.decode('cp1251', errors='replace')
key = 'появилось новое лицо'
i = h.find(key)
st = h.rfind('Дама с собачкой', 200000, i)
print('start', st, 'key', i)
nxt = h.find('В овраге', i)
print('next story at', nxt)
body = h[st:nxt]
body = re.sub(r'<br\s*/?>', '\n', body)
body = re.sub(r'<[^>]+>', '', body)
for a, b in (('&nbsp;', ' '), ('&quot;', '"'), ('&laquo;', '«'), ('&raquo;', '»'), ('&mdash;', '—'), ('&hellip;', '…')):
    body = body.replace(a, b)
body = re.sub(r'\n{3,}', '\n\n', body).strip()
io.open('原文/ru/_dama_sob.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body))
print(body[:250])
print('...TAIL...')
print(body[-350:])
