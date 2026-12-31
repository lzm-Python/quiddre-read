# -*- coding: utf-8 -*-
import re, io, os, json, urllib.request
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
UA = {'User-Agent': 'Mozilla/5.0'}

def get(url, timeout=60):
    req = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(req, timeout=timeout).read()

html = get('https://www.gutenberg.org/browse/scores/top').decode('utf-8', 'ignore')
# 取 "Top 100 EBooks yesterday" 区块
sec = html
for pat in [r'<h2[^>]*>Top 100 EBooks yesterday</h2>(.*?)<h2', r'<h2[^>]*>Top 100 EBooks last 30 days</h2>(.*?)<h2']:
    m = re.search(pat, html, re.S)
    if m:
        sec = m.group(1); break
items = re.findall(r'<li><a href="/ebooks/(\d+)">(.*?)</a>\s*\((\d+)\)\s*by\s*(.*?)</li>', sec, re.S)
print('items', len(items))
for it in items[:8]:
    print(it)
