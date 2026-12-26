# -*- coding: utf-8 -*-
import io, os, re, json, glob
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")

def clean(t):
    s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
    e = t.find('*** END OF THE PROJECT GUTENBERG EBOOK')
    if s > -1 and e > s:
        t = t[t.find('\n', s) + 1:e]
    t = re.sub(r'\[Illustration[^\]]{0,300}\]', '', t)
    lines = t.split('\n')
    META = re.compile(r'^(Produced by|E-?text|Transcriber|Project Gutenberg|Title:|Author:|Release [Dd]ate|Language:|Character set|Credits|Most recently updated|Updated editions|Copyright|This eBook|\*\*\*)', re.I)
    i = 0
    while i < 40 and i < len(lines):
        l = lines[i].strip()
        if not l or META.match(l):
            i += 1; continue
        break
    j = i
    # 书名页短行
    hop = 0
    while j < len(lines) and hop < 160:
        l = lines[j].strip()
        if len(l) > 60 or re.match(r'^(CHAPTER|Chapter|BOOK|PART|ACT|SCENE|PROLOGUE|EPILOGUE)\b', l):
            break
        j += 1; hop += 1
    # 第一章起点
    lim = int(len(lines) * 0.4)
    for m in range(lim):
        if re.match(r'^(CHAPTER|Chapter|BOOK|PART)\s+(I|1)\b', lines[m].strip()):
            j = m; break
    out = '\n'.join(lines[j:]).strip()
    paras = re.split(r'\n\s*\n', out)
    paras = [re.sub(r'[ \t]+', ' ', p.replace('\n', ' ')).strip() for p in paras]
    paras = [p for p in paras if p]
    return '\n\n'.join(paras)

books = json.load(io.open('书目.json', encoding='utf-8'))
en = [b for b in books if b['cat'] == '英文']
for b in en:
    p = b['file']
    t = io.open(p, encoding='utf-8', errors='ignore').read()
    c = clean(t)
    io.open(p, 'w', encoding='utf-8').write(c + '\n')
    b['chars'] = len(c)
    for pt in b.get('parts', []):
        pt['chars'] = len(c)
    print('%s %6d  %s' % (b['id'], len(c), c[:60].replace('\n', ' ')))

io.open('书目.json', 'w', encoding='utf-8').write(json.dumps(books, ensure_ascii=False, indent=1))
print('处理', len(en), '部')
