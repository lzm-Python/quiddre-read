# -*- coding: utf-8 -*-
import io, re, urllib.request

t = io.open('原文/fr/_ContesJourNuit.txt', encoding='utf-8').read()
seg = t[50606:67113]
seg = re.sub(r'\n{3,}', '\n\n', seg).strip()
io.open('原文/fr/_项链.txt', 'w', encoding='utf-8', newline='\n').write(seg + '\n')
print('La Parure chars', len(seg))
print(seg[:300].replace('\n', ' | '))

req = urllib.request.Request('https://www.gutenberg.org/ebooks/search/?query=Miss+Harriet+Maupassant',
                             headers={'User-Agent': 'Mozilla/5.0'})
h = urllib.request.urlopen(req, timeout=90).read().decode('utf-8', 'replace')
items = re.findall(r'href="/ebooks/(\d+)".*?class="title">(.*?)</span>.*?class="subtitle">(.*?)</span>', h, re.S)
print('--- search Miss Harriet ---')
for num, title, sub in items:
    print(num, '|', re.sub(r'<[^>]+>', '', title).strip(), '|', re.sub(r'<[^>]+>', '', sub).strip())
