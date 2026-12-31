# -*- coding: utf-8 -*-
import io, re, sys, html
root = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\ru\\"
jobs = [
    ("_shinel.html", "_Шинель.txt", "В департаменте", "Комментарии"),
    ("_zapiski.html", "_Записки.txt", "Октября 3", "Комментарии"),
]
for src, dst, a1, a2 in jobs:
    t = io.open(root + src, 'rb').read().decode('cp1251', 'ignore')
    t = re.sub(r'(?is)<script.*?</script>', '', t)
    i = t.find(a1)
    j = t.find(a2, i)
    if j < 0:
        j = len(t)
    body = t[i:j]
    body = re.sub(r'(?is)<br\s*/?>', '\n', body)
    body = re.sub(r'(?is)</(p|dd|dl|div|tr|h\d)>', '\n', body)
    body = re.sub(r'(?is)<[^>]+>', '', body)
    body = html.unescape(body).replace('\xa0', ' ')
    body = re.sub(r'[ \t]+', ' ', body)
    paras = []
    for line in body.split('\n'):
        line = line.strip()
        if not line:
            continue
        if paras and not re.search(r'[.!?…»:;,—-]$', paras[-1]) and paras[-1][-1:].islower():
            paras[-1] = paras[-1] + ' ' + line
        else:
            paras.append(line)
    txt = '\n\n'.join(paras)
    txt = re.sub(r'-{5,}', '', txt)
    txt = re.sub(r'\n{3,}', '\n\n', txt).strip()
    io.open(root + dst, 'w', encoding='utf-8').write(txt)
    print(dst, len(txt), 'paras', len(paras))
    print(txt[:200].replace('\n', ' / '))
