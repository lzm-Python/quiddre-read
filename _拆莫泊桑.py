# -*- coding: utf-8 -*-
import io, os, re
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
t = io.open(os.path.join(os.environ['TEMP'], 'm17590.txt'), encoding='utf-8', errors='ignore').read()
end = t.find('*** END')
t = t[:end]

pat = re.compile(r'(?m)^([A-ZÀ-ÿ][A-ZÀ-ÿ\'\- ]{2,60})\s*$')
heads = []
for m in pat.finditer(t):
    name = m.group(1).strip()
    if 'TABLE' in name or 'GUTENBERG' in name or 'PARIS' in name or 'PROJECT' in name:
        continue
    if len(name.split()) > 6:
        continue
    heads.append((m.start(), name))

# 去重：同一标题连续出现两次（插图前后），保留后一个
clean = []
for pos, name in heads:
    if clean and clean[-1][1] == name and pos - clean[-1][0] < 200:
        clean[-1] = (pos, name)
    else:
        clean.append((pos, name))

for p, n in clean:
    print(p, n)

want = ['LA PARURE', 'LE BONHEUR', 'LE VIEUX']
os.makedirs('原文/fr', exist_ok=True)
idx = {n: i for i, (p, n) in enumerate(clean)}
for n in want:
    i = idx[n]
    st = clean[i][0]
    en = clean[i + 1][0] if i + 1 < len(clean) else len(t)
    seg = t[st:en]
    seg = seg.split('\n', 1)[1]
    seg = re.sub(r'\[Illustration\]', '', seg)
    lines = [re.sub(r'[ \t]+', ' ', x).strip() for x in seg.split('\n')]
    lines = [x for x in lines if x and not re.fullmatch(r'\d+', x)]
    seg = '\n\n'.join(lines)
    fn = n.title().replace(' ', '_')
    io.open(f'原文/fr/_{fn}.txt', 'w', encoding='utf-8').write(seg)
    print('WROTE', fn, len(seg))
