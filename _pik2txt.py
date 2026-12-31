# -*- coding: utf-8 -*-
import io, re
base = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\ru\\"
s = io.open(base + '_pik.html', 'rb').read().decode('cp1251', 'ignore')
s = re.sub(r'(?is)<(script|style).*?</\1>', '', s)
s = re.sub(r'(?i)<br\s*/?>', '\n', s)
s = re.sub(r'(?is)<p[^>]*>', '\n\n', s)
s = re.sub(r'(?is)</p>', '\n', s)
s = re.sub(r'(?is)<h[1-6][^>]*>', '\n\n', s)
s = re.sub(r'<[^>]+>', '', s)
import html
s = html.unescape(s).replace('\xa0', ' ')
lines = [l.strip() for l in s.split('\n')]
out, inbody = [], False
i = 0
while i < len(lines):
    l = lines[i]
    if not inbody:
        if l.startswith('ПИКОВАЯ ДАМА'):
            inbody = True
            out.append(l)
    else:
        if l.startswith('Комментарии') or l.startswith('Впервые напечатано') or 'Публичная Электронная' in l or 'Версия' in l:
            break
        if l:
            out.append(l)
    i += 1
txt = '\n\n'.join(out)
io.open(base + '_Пиковая.txt', 'w', encoding='utf-8').write(txt + '\n')
print(len(txt), len(out))
print(out[0][:120])
print(out[-1][:120])
