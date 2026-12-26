# -*- coding: utf-8 -*-
import io, re, sys
p = sys.argv[1]
t = io.open(p, 'rb').read().decode('cp1251', 'ignore')
pat = re.compile(r'<a\s+href=("?)([^"\s>]+)\1[^>]*>(.*?)</a>', re.S)
kw = sys.argv[2:]
for m in pat.finditer(t):
    txt = re.sub(r'<[^>]+>', '', m.group(3))
    txt = re.sub(r'\s+', ' ', txt).strip()
    if not kw or any(k.lower() in txt.lower() for k in kw):
        print(m.group(2), '|', txt[:80])
