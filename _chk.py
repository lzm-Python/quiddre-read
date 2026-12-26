# -*- coding: utf-8 -*-
import urllib.request, re
h = urllib.request.urlopen(urllib.request.Request('https://www.aozora.gr.jp/index_pages/person879.html', headers={'User-Agent': 'Mozilla/5.0'}), timeout=90).read().decode('utf-8', 'ignore')
ts = re.findall(r'card(\d+)\.html"[^>]*>(.*?)</a>', h, re.S)
for n, t in ts:
    t = re.sub(r'<[^>]+>', '', t).strip()
    if '蜘蛛' in t or '藪' in t or '芋粥' in t or '地獄' in t:
        print(n, t)
