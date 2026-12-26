# -*- coding: utf-8 -*-
import io, re, urllib.request

# ---- 1. 下载卷10，切 MON ONCLE JULES ----
raw = urllib.request.urlopen('https://www.gutenberg.org/cache/epub/55167/pg55167.txt', timeout=180).read().decode('utf-8', 'replace')
t = raw.replace('\r\n', '\n')
i = t.upper().find('MON ONCLE JULES')
print('oncle jules at', i)
if i > 0:
    rest = t[i:]
    # 下一个全大写标题行作为结束
    m = re.search(r'\n[A-ZÉÈÀÇ\'’\- ]{6,60}\n', rest[40:])
    end = 40 + m.start() if m else len(rest)
    seg = rest[:end]
    io.open('原文/fr/_我的叔叔于勒.txt', 'w', encoding='utf-8', newline='\n').write(seg.strip() + '\n')
    print('chars', len(seg), 'HEAD', seg[:200].replace('\n', ' | '))
    print('TAIL', seg[-200:].replace('\n', ' | '))


# ---- 2. 重排两篇：段内软换行合并 ----
def reflow(path):
    s = io.open(path, encoding='utf-8').read()
    s = re.sub(r'\[Illustration[^\]]*\]', '', s)
    paras = []
    for p in re.split(r'\n\s*\n', s):
        p = re.sub(r'\s*\n\s*', ' ', p).strip()
        p = re.sub(r'[ \t]+', ' ', p)
        if p:
            paras.append(p)
    out = '\n\n'.join(paras)
    io.open(path, 'w', encoding='utf-8', newline='\n').write(out + '\n')
    print(path, 'paras', len(paras), 'chars', len(out))
    return out


for p in ['原文/fr/_项链.txt', '原文/fr/_我的叔叔于勒.txt']:
    try:
        out = reflow(p)
        print('  HEAD', out[:220].replace('\n', ' | '))
    except FileNotFoundError:
        print('missing', p)
