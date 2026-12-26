# -*- coding: utf-8 -*-
import io, re, urllib.request

raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/14790/pg14790.txt', timeout=180).read().decode('utf-8', 'replace')
t = raw.replace('\r\n', '\n')
io.open('原文/fr/_ContesJourNuit.txt', 'w', encoding='utf-8', newline='\n').write(t)
print('len', len(t))
for m in re.finditer(r'^[A-ZÉÈÀÇ\'’\- ]{4,60}$', t, re.M):
    print(m.start(), repr(m.group(0)))
