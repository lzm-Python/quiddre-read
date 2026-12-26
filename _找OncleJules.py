# -*- coding: utf-8 -*-
import re, urllib.request


def search(q):
    req = urllib.request.Request('https://www.gutenberg.org/ebooks/search/?query=' + q,
                                 headers={'User-Agent': 'Mozilla/5.0'})
    h = urllib.request.urlopen(req, timeout=90).read().decode('utf-8', 'replace')
    items = re.findall(r'href="/ebooks/(\d+)".*?class="title">(.*?)</span>.*?class="subtitle">(.*?)</span>', h, re.S)
    print('== query', q)
    for num, title, sub in items:
        print(' ', num, '|', re.sub(r'<[^>]+>', '', title).strip(), '|', re.sub(r'<[^>]+>', '', sub).strip())


search('oncle+Jules')
search('maupassant+oeuvres+completes')
