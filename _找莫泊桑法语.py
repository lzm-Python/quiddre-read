# -*- coding: utf-8 -*-
import re, urllib.request
req = urllib.request.Request('https://www.gutenberg.org/ebooks/search/?query=maupassant&submit_search=Go%21',
                             headers={'User-Agent': 'Mozilla/5.0'})
h = urllib.request.urlopen(req, timeout=90).read().decode('utf-8', 'replace')
items = re.findall(r'<li class="booklink">.*?href="/ebooks/(\d+)".*?class="title">(.*?)</span>.*?class="subtitle">(.*?)</span>', h, re.S)
for num, title, sub in items:
    print(num, '|', re.sub(r'<[^>]+>', '', title).strip(), '|', re.sub(r'<[^>]+>', '', sub).strip())
