# -*- coding: utf-8 -*-
import io, os, json
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
books = json.load(io.open('书目.json', encoding='utf-8'))
books = [b for b in books if b['id'] != 'en-76864']
p = '英文/76864.txt'
if os.path.exists(p): os.remove(p)
io.open('书目.json', 'w', encoding='utf-8').write(json.dumps(books, ensure_ascii=False, indent=1))
en = [b for b in books if b['cat'] == '英文']
print('书目', len(books), '英文', len(en), '总字符', sum(b['chars'] for b in en))
for b in en[:5]: print(b['id'], b['title'][:40], b['author'])
