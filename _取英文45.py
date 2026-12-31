# -*- coding: utf-8 -*-
import re, io, os, json, time, urllib.request
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
UA = {'User-Agent': 'Mozilla/5.0'}
os.makedirs('英文', exist_ok=True)

def get(url, timeout=90, tries=3):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            return urllib.request.urlopen(req, timeout=timeout).read()
        except Exception as e:
            if k == tries - 1:
                return None
            time.sleep(3)

html = get('https://www.gutenberg.org/browse/scores/top').decode('utf-8', 'ignore')
items = []
for sec in ['books-last1', 'books-last30']:
    m = re.search(r'<h2 id="%s">(.*?)<ol>(.*?)</ol>' % sec, html, re.S)
    if not m:
        continue
    for id_, raw in re.findall(r'<a href="/ebooks/(\d+)">(.*?)</a>', m.group(2), re.S):
        raw = re.sub(r'<[^>]+>', '', raw)
        raw = re.sub(r'\s*\(\d+\)\s*$', '', raw).strip()
        if ' by ' not in raw:
            continue
        title, author = raw.rsplit(' by ', 1)
        items.append((id_, title.strip(), author.strip()))
# 去重，保序
seen = set(); uniq = []
for it in items:
    if it[0] in seen: continue
    seen.add(it[0]); uniq.append(it)
print('候选', len(uniq))

books = json.load(io.open('书目.json', encoding='utf-8'))
exist_ids = set(str(b['id']) for b in books)
LIMIT = 45
added = []
for id_, title, author in uniq:
    if len(added) >= LIMIT: break
    eid = 'en-' + id_
    if eid in exist_ids: continue
    if re.search(r'[\u4e00-\u9fff]', title):
        continue
    dest = '英文/%s.txt' % id_
    if os.path.exists(dest):
        txt = io.open(dest, encoding='utf-8', errors='ignore').read()
    else:
        raw = get('https://www.gutenberg.org/cache/epub/%s/pg%s.txt' % (id_, id_))
        if not raw:
            print('跳过', id_, '下载失败'); continue
        txt = None
        for enc in ('utf-8-sig', 'utf-8', 'latin-1'):
            try:
                txt = raw.decode(enc); break
            except Exception:
                continue
        if not txt: continue
        if len(txt) < 20000:
            print('跳过', id_, '太短'); continue
        if len(txt) > 3200000:
            print('跳过', id_, '太长', len(txt)); continue
        io.open(dest, 'w', encoding='utf-8').write(txt)
        time.sleep(0.6)
    n = len(txt)
    title_clean = re.sub(r'\s+', ' ', title).strip()
    books.append({
        "id": eid,
        "title": title_clean,
        "author": author,
        "chars": n,
        "cat": "英文",
        "source": "古登堡",
        "file": "英文/%s.txt" % id_,
        "file_hant": "英文/%s.txt" % id_,
        "parts": [{"label": "Original", "file": "英文/%s.txt" % id_, "file_hant": "英文/%s.txt" % id_, "chars": n}]
    })
    added.append((eid, title_clean, author, n))
    print('+', eid, n, title_clean[:40])

io.open('书目.json', 'w', encoding='utf-8').write(json.dumps(books, ensure_ascii=False, indent=1))
print('新增', len(added), '书目共', len(books))
