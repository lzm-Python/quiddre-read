# -*- coding: utf-8 -*-
import io, re
raw = open(r'C:\Users\ADMINI~1\AppData\Local\Temp\chehov_t10.html', 'rb').read()
h = raw.decode('cp1251', errors='replace')
key = 'появилось новое лицо'
i = h.find(key)
st = h.rfind('ДАМА С СОБАЧКОЙ', 0, i)
nxt = h.find('В овраге', i)
print(st, i, nxt)
body = h[st:nxt]
body = re.sub(r'<DD>', '\n\n', body, flags=re.I)
body = re.sub(r'<br\s*/?>', '\n', body, flags=re.I)
body = re.sub(r'<[^>]+>', '', body)
for a, b in (('&nbsp;', ' '), ('&quot;', '"'), ('&laquo;', '«'), ('&raquo;', '»'), ('&mdash;', '—'), ('&hellip;', '…')):
    body = body.replace(a, b)
body = body.replace('\u00a0', ' ')
lines = []
for ln in body.split('\n'):
    ln = ln.strip()
    ln = re.sub(r'^[-–]+\s*', '', ln)
    if ln:
        lines.append(ln)
body = '\n\n'.join(lines)
io.open('原文/ru/_dama_sob.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body))
print(body[:300])
print('...TAIL...')
print(body[-350:])
