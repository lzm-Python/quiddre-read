import json, os, re, urllib.request

IDS = [1023, 11, 1184, 12, 1232, 1257, 16, 45, 5230, 98, 996, 74]
CH = re.compile(r'^(CHAPTER|Chapter|ACT|Scene)\s+[IVXLC0-9]+[\.\s]')


def paragraphs(t):
    out = []
    for para in re.split(r'\n\s*\n', t):
        p = re.sub(r'[ \t]*\n[ \t]*', ' ', para).strip()
        p = re.sub(r'[ \t]+', ' ', p)
        if p:
            out.append(p)
    return out


def clean(raw):
    t = raw.replace('\r\n', '\n')
    s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
    e = t.find('*** END OF THE PROJECT GUTENBERG EBOOK')
    if s > -1 and e > s:
        t = t[t.index('\n', s) + 1:e]
    t = re.sub(r'\[Illustration[^\]]{0,300}\]', '', t)
    lines = [l for l in t.split('\n')
             if l.strip() not in (']', '[', '[]') and not l.strip().startswith('[Illustration')]
    paras = paragraphs('\n'.join(lines))
    k = 0
    while k < min(80, len(paras)):
        p = paras[k]
        if CH.match(p):
            c = 0
            j = k
            while j < len(paras) and CH.match(paras[j]):
                c += 1
                j += 1
            if c >= 3:
                k = j
                continue
            break
        if p.startswith('CONTENTS') or p.startswith('Table of Contents'):
            k += 1
            continue
        letters = [ch for ch in p if ch.isalpha()]
        if len(letters) > 3:
            up = sum(1 for ch in letters if ch.isupper()) / len(letters)
            if up > 0.85 and '.' not in p and len(p) < 200:
                k += 1
                continue
        break
    return '\n\n'.join(paras[k:])


books = json.load(open('书目.json', encoding='utf-8'))
byid = {b['id']: b for b in books}
for gid in IDS:
    url = 'https://www.gutenberg.org/cache/epub/%d/pg%d.txt' % (gid, gid)
    raw = urllib.request.urlopen(url, timeout=180).read().decode('utf-8', 'replace')
    txt = clean(raw)
    if gid == 74:
        i = txt.find('PREFACE')
        if i > 0:
            txt = txt[i:]
    path = '英文/%d.txt' % gid
    open(path, 'w', encoding='utf-8').write(txt)
    c = len(re.sub(r'\s', '', txt))
    b = byid.get('en-%d' % gid)
    if b:
        b['chars'] = c
        b['parts'][0]['chars'] = c
    print(gid, len(txt), '|', txt[:70].replace('\n', '|'))

json.dump(books, open('书目.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('saved', len(books))
