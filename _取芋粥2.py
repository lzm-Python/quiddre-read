# -*- coding: utf-8 -*-
import io, re, html, urllib.request

def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=90).read()

card = get('https://www.aozora.gr.jp/cards/000879/card55.html')
h = card.decode('shift_jis', 'ignore')
m = re.findall(r'href="(\./files/[^"]+\.html)"', h)
print('files', m[:3])
url = 'https://www.aozora.gr.jp/cards/000879/' + m[0].replace('./', '')
raw = get(url)
io.open(r'原文\ja\_芋粥.html', 'wb').write(raw)
print('bytes', len(raw), url)
