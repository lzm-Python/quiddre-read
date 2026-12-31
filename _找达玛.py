# -*- coding: utf-8 -*-
import io
raw = open(r'C:\Users\ADMINI~1\AppData\Local\Temp\chehov_idx.html', 'rb').read()
for enc in ('cp1251', 'utf-8'):
    try:
        h = raw.decode(enc)
        ok = True
        break
    except Exception:
        ok = False
print('enc', enc if ok else None, len(h))
i = h.lower().find('собачк')
print(i)
print(h[max(0, i - 600):i + 200])
