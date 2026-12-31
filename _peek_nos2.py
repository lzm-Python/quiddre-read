# -*- coding: utf-8 -*-
import io, re, html
base = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\ru\\"
s = io.open(base + '_nos.html', 'rb').read().decode('cp1251', 'ignore')
s = re.sub(r'(?is)<(script|style).*?</\1>', '', s)
s = re.sub(r'(?i)<br\s*/?>', '\n', s)
s = re.sub(r'(?is)</?p[^>]*>', '\n', s)
s = re.sub(r'<[^>]+>', '', s)
s = html.unescape(s).replace('\xa0', ' ')
lines = [l.strip() for l in s.split('\n') if l.strip()]
for i in range(195, min(len(lines), 236)):
    print(i, lines[i][:80])
