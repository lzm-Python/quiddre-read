# -*- coding: utf-8 -*-
import io, re
t = io.open('原文/ru/_razgrom_full.txt', encoding='utf-8').read()
s = t[194138:211770]
s = s.replace('\xa0', ' ')
s = re.sub(r'(?m)^\s*IX\.?\s*Мечик в отряде\s*$', '', s)
s = re.sub(r'\n{3,}', '\n\n', s).strip()
io.open('原文/ru/_razgrom_9.txt', 'w', encoding='utf-8').write(s + '\n')
print('ch9', len(s))

h = io.open(r'C:\Users\ADMINI~1\AppData\Local\Temp\toshishun_card.html', encoding='utf-8', errors='replace').read()
print(len(h))
for m in re.finditer(r'href="([^"]*files/[^"]+)"', h):
    print(m.group(1))
