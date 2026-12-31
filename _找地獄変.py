# -*- coding: utf-8 -*-
import io, re
p = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\ja\_akutagawa_idx.html"
raw = io.open(p, 'rb').read()
for enc in ('utf-8', 'shift_jis', 'euc-jp'):
    try:
        s = raw.decode(enc)
        if '地獄変' in s or '地獄' in s:
            print('ENC', enc, len(s))
            for m in re.finditer(r'href="([^"]+\.html)"[^>]*>([^<]{1,40})</a>', s):
                t = m.group(2)
                if '地獄' in t:
                    print(' ->', m.group(1), '|', t)
            break
    except Exception as e:
        print(enc, 'fail')
