# -*- coding: utf-8 -*-
import re, io, os, urllib.request
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
UA = {'User-Agent': 'Mozilla/5.0'}
req = urllib.request.Request('https://www.gutenberg.org/browse/scores/top', headers=UA)
html = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'ignore')
io.open('_top.html', 'w', encoding='utf-8').write(html)
i = html.find('Top 100 EBooks')
print(html[i-200:i+1200])
