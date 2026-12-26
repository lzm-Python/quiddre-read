# -*- coding: utf-8 -*-
import re, urllib.request

raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/4280/pg4280.txt', timeout=300).read().decode('utf-8', 'replace')
t = raw.replace('\r\n', '\n')
s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
t = t[t.index('\n', s) + 1:]
open('原文/kant_raw.txt', 'w', encoding='utf-8', newline='\n').write(t)
print('len', len(t))
for kw in ['PREFACE', 'Preface', 'INTRODUCTION', 'Introduction',
           'TRANSCENDENTAL DOCTRINE OF ELEMENTS', 'FIRST DIVISION',
           'TRANSCENDENTAL DOCTRINE OF THE FACULTY']:
    pos = [m.start() for m in re.finditer(re.escape(kw), t)]
    print(kw, pos[:6])
