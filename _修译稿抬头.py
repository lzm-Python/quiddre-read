import io, json, os, opencc

ROOT = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库"
os.chdir(ROOT)

p = '译文/骑兵军选.txt'
t = io.open(p, encoding='utf-8').read().lstrip('\ufeff')
lines = t.split('\n')
# 去掉开头的书名行与署名行，避免阅读页重复
while lines and (lines[0].strip() in ('骑兵军（选译）', '') or 'Quiddre Read 译' in lines[0]):
    lines.pop(0)
io.open(p, 'w', encoding='utf-8').write('\n'.join(lines).strip() + '\n')

# 高尔基作者名精简
d = json.load(io.open('译作.json', encoding='utf-8'))
for b in d['books']:
    if b['id'] == 'tr-petrel':
        b['author'] = '〔苏〕高尔基'
        if b['file'].endswith('海燕之歌.txt'):
            s = io.open('译文/海燕之歌.txt', encoding='utf-8').read()
            s = s.replace('〔苏〕马克西姆·高尔基 著　Quiddre Read 译', '〔苏〕高尔基 著　Quiddre Read 译')
            io.open('译文/海燕之歌.txt', 'w', encoding='utf-8').write(s)
json.dump(d, io.open('译作.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

books = json.load(io.open('书目.json', encoding='utf-8'))
for b in books:
    if b['id'] == 'tr-petrel':
        b['author'] = '〔苏〕高尔基'

c = opencc.OpenCC('s2tw')
for n in ['快乐王子', '泄密的心', '伊索寓言选', '海燕之歌', '骑兵军选']:
    s = io.open(f'译文/{n}.txt', encoding='utf-8').read()
    io.open(f'译文/繁体/{n}.txt', 'w', encoding='utf-8').write(c.convert(s))

json.dump(books, io.open('书目.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', io.open('译文/骑兵军选.txt', encoding='utf-8').read()[:60])
