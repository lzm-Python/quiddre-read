# -*- coding: utf-8 -*-
import io, re
raw = open(r'C:\Users\ADMINI~1\AppData\Local\Temp\chehov_t10.html', 'rb').read()
h = raw.decode('cp1251', errors='replace')
key = 'появилось новое лицо'
i = h.find(key)
st = h.rfind('ДАМА С СОБАЧКОЙ', 0, i)
nxt = h.find('В овраге', i)
body = h[st:nxt]
# 截掉注释
for marker in ('<a href="#109">', 'Примечания'):
    j = body.find(marker)
    if j > 5000:
        body = body[:j]
        break
body = re.sub(r'<DD>', '\x00', body, flags=re.I)
body = re.sub(r'<br\s*/?>', ' ', body, flags=re.I)
body = re.sub(r'<[^>]+>', '', body)
for a, b in (('&nbsp;', ' '), ('&quot;', '"'), ('&laquo;', '«'), ('&raquo;', '»'), ('&mdash;', '—'), ('&hellip;', '…')):
    body = body.replace(a, b)
chunks = []
for ch in body.split('\x00'):
    ch = re.sub(r'\s+', ' ', ch).strip()
    ch = re.sub(r'^[-–]+\s*', '', ch)
    if ch and ch not in ('ДАМА С СОБАЧКОЙ',):
        chunks.append(ch)
body = '\n\n'.join(chunks)
io.open('原文/ru/_dama_sob.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body), len(chunks))
print(body[:600])
print('...TAIL...')
print(body[-500:])
