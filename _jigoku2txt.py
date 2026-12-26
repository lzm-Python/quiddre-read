# -*- coding: utf-8 -*-
import io, re, html
base = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\ja\\"
s = io.open(base + '_jigoku_new.html', 'rb').read().decode('shift_jis', 'ignore')
s = re.sub(r'(?is)<(script|style).*?</\1>', '', s)
# 去掉 ruby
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
        if '地獄変' in t:
            start = True
            out.append('地獄変')
        continue
    if t.startswith('底本') or '青空文庫作成ファイル' in t or t.startswith('※') and '入力' in t:
        break
    out.append(l)
txt = '\n'.join(out)
txt = re.sub(r'\n{3,}', '\n\n', txt).strip()
io.open(base + '_地獄変.txt', 'w', encoding='utf-8').write(txt + '\n')
print(len(txt), txt.count('\n'))
print(txt[:400])
print('...TAIL...')
print(txt[-400:])
