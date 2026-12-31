# -*- coding: utf-8 -*-
import io, re
raw = open(r'C:\Users\ADMINI~1\AppData\Local\Temp\chehov_t10.html', 'rb').read()
h = raw.decode('cp1251', errors='replace')
i = h.find('Дама с собачкой')
print('first', i)
idxs = [m.start() for m in re.finditer('Дама с собачкой', h)]
print(idxs[:10])
# 取正文：从第二次出现（第一次可能是目录）
start = idxs[1] if len(idxs) > 1 else idxs[0]
seg = h[start:start + 80000]
end = seg.find('В овраге')
print('end', end)
body = seg[:end] if end > 2000 else seg
body = re.sub(r'<br\s*/?>', '\n', body)
body = re.sub(r'<[^>]+>', '', body)
body = body.replace('&nbsp;', ' ').replace('&quot;', '"').replace('&laquo;', '«').replace('&raquo;', '»').replace('&mdash;', '—')
body = re.sub(r'\n{3,}', '\n\n', body).strip()
io.open('原文/ru/_dama_sob.txt', 'w', encoding='utf-8').write(body + '\n')
print(len(body))
print(body[:300])
