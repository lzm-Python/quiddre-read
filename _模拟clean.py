# -*- coding: utf-8 -*-
import io, re, os
os.chdir(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
t = io.open('英文/1342.txt', encoding='utf-8').read()
s = t.find('*** START OF THE PROJECT GUTENBERG EBOOK')
e = t.find('*** END OF THE PROJECT GUTENBERG EBOOK')
body = t[t.find('\n', s)+1:e] if (s > -1 and e > s) else t
body = re.sub(r'\[Illustration[\s\S]*?\]\s*', '', body)
lines = body.split('\n')
META = re.compile(r'^(Produced by|E-?text|Transcriber|Project Gutenberg|Title:|Author:|Release [Dd]ate|Language:|Character set|Credits|Most recently updated|Updated editions|Copyright|This eBook|\*\*\*)', re.I)
i = 0
while i < 40 and i < len(lines):
    l = lines[i].strip()
    if not l or META.match(l):
        i += 1; continue
    break
j = i
if lines[j].strip() == 'Pride and Prejudice':
    j += 1
while j < i + 4 and j < len(lines):
    l = lines[j].strip()
    if not l:
        j += 1; continue
    if re.match(r'^(版本|作者|校注|底本)', l) or (len(l) <= 12 and not re.search('[。，；：、]', l)):
        j += 1; continue
    break
# 短行跳过
k = j; hop = 0
while k < len(lines) and hop < 160:
    l = lines[k].strip()
    if len(l) > 60 or re.match(r'^(CHAPTER|Chapter|BOOK|PART|ACT|SCENE|PROLOGUE|EPILOGUE)\b', l):
        break
    k += 1; hop += 1
if hop < 160:
    j = k
lim = min(len(lines), int(len(lines) * 0.4))
hit = -1
for m in range(0, lim):
    if re.match(r'^(CHAPTER|Chapter|BOOK|PART)\s+(I|1)\b', lines[m].strip()):
        hit = m; break
print('lines', len(lines), 'j', j, 'lim', lim, 'hit', hit, repr(lines[hit]) if hit > -1 else '')
print('--- 前 3 行 ---')
for l in lines[j:j+3]:
    print(repr(l[:80]))
