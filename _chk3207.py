# -*- coding: utf-8 -*-
import re, urllib.request
raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/3207/pg3207.txt', timeout=180).read().decode('utf-8', 'replace')
t = raw.replace('\r\n', '\n')
for m in re.finditer(r'NATURE', t):
    print(m.start(), repr(t[m.start()-60:m.start()+160]))
