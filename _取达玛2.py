# -*- coding: utf-8 -*-
import io, re
raw = open(r'C:\Users\ADMINI~1\AppData\Local\Temp\chehov_t10.html', 'rb').read()
h = raw.decode('cp1251', errors='replace')
start = 518833
seg = h[start:]
end = seg.find('В овраге')
print('end', end)
body = seg[:end]
body = re.sub(r'<br\s*/?>', '\n', body)
body = re.sub(r'<[^>]+>', '', body)
body = body.replace('&nbsp;', ' ').replace('&quot;', '"').replace('&laquo;', '«').replace('&raquo;', '»').replace('&mdash;', '—').replace('&hellip;', '…')
body = re.sub(r'\n{3,}', '\n\n', body).strip()
io.open('原文/ru/_dama_sob.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body))
print(body[:400])
print('...TAIL...')
print(body[-300:])
