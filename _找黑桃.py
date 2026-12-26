# -*- coding: utf-8 -*-
import io, re
p = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\ru\_pushkin_idx.html"
s = io.open(p, 'rb').read().decode('cp1251', 'ignore')
for m in re.finditer(r'href\s*=\s*"?([^"\s>]+\.shtml)"?[^>]*>(.{0,120}?)</a>', s, re.S | re.I):
    t = re.sub(r'<[^>]+>', '', m.group(2)).strip()
    if 'Пиков' in t or 'Пиков' in m.group(1):
        print(m.group(1), '|', t)
print('---总链接', len(re.findall(r'href', s, re.I)))
