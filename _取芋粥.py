# -*- coding: utf-8 -*-
import io, re, html, os, urllib.request

base = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\ja\\"
os.makedirs(base, exist_ok=True)

card = 'https://www.aozora.gr.jp/cards/000879/card127.html'
req = urllib.request.Request(card, headers={'User-Agent': 'Mozilla/5.0'})
h = urllib.request.urlopen(req, timeout=60).read().decode('shift_jis', 'ignore')
m = re.findall(r'href="(\.\./files/[^"]+\.html)"', h)
print('candidates', m[:5])
if not m:
    raise SystemExit('no file link')
url = 'https://www.aozora.gr.jp/cards/000879/' + m[0].replace('../', '')
print('url', url)
raw = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=90).read()
io.open(base + '_芋粥.html', 'wb').write(raw)
print('bytes', len(raw))
