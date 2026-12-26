# -*- coding: utf-8 -*-
import io, re, html

base = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\ja\\"
s = io.open(base + '_芋粥.html', 'rb').read().decode('shift_jis', 'ignore')
s = re.sub(r'(?is)<(script|style).*?</\1>', '', s)
s = re.sub(r'(?is)<ruby>.*?</ruby>', lambda m: re.sub(r'<[^>]+>', '', m.group(0)), s)
s = re.sub(r'(?is)<rt>.*?</rt>', '', s)
s = re.sub(r'(?i)<br\s*/?>', '\n', s)
s = re.sub(r'(?is)</?p[^>]*>', '\n\n', s)
s = re.sub(r'(?is)<div[^>]*class="jisage[^"]*"[^>]*>', '\n　　', s)
s = re.sub(r'<[^>]+>', '', s)
s = html.unescape(s).replace('\u3000', '　')
lines = [l.rstrip() for l in s.split('\n')]
out = []
start = False
for l in lines:
    t = l.strip('　 \t')
    if not start:
        if t == '芋粥':
            start = True
            out.append('芋粥')
        continue
    if t.startswith('底本') or '青空文庫作成ファイル' in t:
        break
    out.append(l)
txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip()
io.open(base + '_芋粥.txt', 'w', encoding='utf-8').write(txt + '\n')
print('chars', len(txt), 'lines', txt.count('\n'))
print(txt[:600])
print('---TAIL---')
print(txt[-300:])
