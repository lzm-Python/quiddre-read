# -*- coding: utf-8 -*-
import io, os, re, json, time, urllib.request
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
UA = {'User-Agent': 'Mozilla/5.0'}

TOC = re.compile(r'(?:CHAPTER|Chapter|BOOK|PART|ACT)\s+(?:[IVXLC]+|\d+)')
HEAD = re.compile(r'^(Produced by|E-?text|Transcriber|Project Gutenberg|Title:|Author:|Release [Dd]ate|Language:|Character set|Credits|Most recently updated|Updated editions|Copyright|This eBook|\*\*\*|\[|Contents|CONTENTS|Table of Contents|PRINTED IN)', re.I)

def fetch(gid):
    for k in range(3):
        try:
            req = urllib.request.Request('https://www.gutenberg.org/cache/epub/%s/pg%s.txt' % (gid, gid), headers=UA)
            return urllib.request.urlopen(req, timeout=90).read()
        except Exception:
            time.sleep(3)
    return None

def clean(raw):
    t = raw
    for enc in ('utf-8-sig', 'utf-8', 'latin-1'):
        try:
            t = raw.decode(enc); break
        except Exception:
            continue
    s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
    e = t.find('*** END OF THE PROJECT GUTENBERG EBOOK')
    if s > -1 and e > s:
        t = t[t.find('\n', s) + 1:e]
    t = re.sub(r'\[Illustration[^\]]{0,300}\]', '', t)
    paras = []
    for p in re.split(r'\n\s*\n', t):
        q = re.sub(r'[ \t]+', ' ', p.replace('\n', ' ')).strip()
        if not q:
            continue
        if re.search(r'\.(jpg|jpeg|png|gif)\b|Full Size|bookcover', q, re.I):
            continue
        paras.append(q)
    # 去掉书头：目录段、宣传/注释段、书名页短段
    while paras:
        p = paras[0]
        if len(TOC.findall(p)) >= 2:          # 目录
            paras.pop(0); continue
        if len(p) < 300 and HEAD.match(p):
            paras.pop(0); continue
        if len(p) <= 45 and not re.search(r'[.!?"”]', p):
            paras.pop(0); continue
        if len(p) < 200 and p.upper() == p and re.search(r'[A-Z]{3,}', p):
            paras.pop(0); continue
        if len(p) < 120 and re.match(r'^by\s', p, re.I):
            paras.pop(0); continue
        if len(p) < 220 and re.search(r'(Publishers?|Publishing|Company|Press|London|New York|Boston|Illustrated\.)', p) and len(TOC.findall(p)) == 0:
            paras.pop(0); continue
        break
    # 目录若仍混在开头段，拆行
    out = []
    for p in paras:
        if len(TOC.findall(p)) >= 2 and len(p) < 2000:
            p = re.sub(r'(?=(?:CHAPTER|Chapter|BOOK|PART|ACT)\s+(?:[IVXLC]+|\d+))', '\n', p).strip('\n')
        out.append(p)
    return '\n\n'.join(out)

books = json.load(io.open('书目.json', encoding='utf-8'))
en = [b for b in books if b['cat'] == '英文']
for b in en:
    gid = b['id'][3:]
    raw = fetch(gid)
    if not raw:
        print('!! 下载失败', gid); continue
    c = clean(raw) + '\n'
    io.open(b['file'], 'w', encoding='utf-8').write(c)
    b['chars'] = len(c)
    for pt in b.get('parts', []):
        pt['chars'] = len(c)
    print('%s %6d %s' % (b['id'], len(c), c[:64].replace('\n', ' | ')))
io.open('书目.json', 'w', encoding='utf-8').write(json.dumps(books, ensure_ascii=False, indent=1))
print('完成', len(en))
