# -*- coding: utf-8 -*-
import io, re
base = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\ja\\"
for f in ('_c61.html', '_c60.html'):
    s = io.open(base + f, 'rb').read().decode('utf-8', 'ignore')
    print('==', f)
    for m in re.finditer(r'href="([^"]*files/[^"]+)"', s):
        print(' ', m.group(1))
