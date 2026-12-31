# -*- coding: utf-8 -*-
import io, re, html, urllib.request

BASE = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\ja\\"
TASKS = [('蜘蛛の糸', 92), ('藪の中', 179)]


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=90).read()


def dec(raw):
    for enc in ('utf-8', 'shift_jis', 'cp932'):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode('shift_jis', 'ignore')


for title, num in TASKS:
    card = dec(get(f'https://www.aozora.gr.jp/cards/000879/card{num}.html'))
    m = re.findall(r'href="(\./files/[^"]+\.html)"', card)
    url = 'https://www.aozora.gr.jp/cards/000879/' + m[0].replace('./', '')
    raw = get(url)
    io.open(BASE + f'_{title}.html', 'wb').write(raw)
    s = dec(raw)
    print(title, num, len(raw), url, 'enc-guess', s[:80].replace('\n', ' '))

    s = re.sub(r'(?is)<(script|style).*?</\1>', '', s)
    s = re.sub(r'(?is)<ruby>.*?</ruby>', lambda mm: re.sub(r'<[^>]+>', '', mm.group(0)), s)
    s = re.sub(r'(?is)<rt>.*?</rt>', '', s)
    s = re.sub(r'(?i)<br\s*/?>', '\n', s)
    s = re.sub(r'(?is)</?p[^>]*>', '\n\n', s)
    s = re.sub(r'(?is)<div[^>]*class="jisage[^"]*"[^>]*>', '\n　　', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s).replace('\u3000', '　')
    lines = [l.rstrip() for l in s.split('\n')]
    out, started = [], False
    for l in lines:
        t = l.strip('　 \t')
        if not started:
            if t == title:
                started = True
                out.append(title)
            continue
        if t.startswith('底本') or '青空文庫作成ファイル' in t:
            break
        out.append(l)
    txt = re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).strip()
    io.open(BASE + f'_{title}.txt', 'w', encoding='utf-8').write(txt + '\n')
    print('  chars', len(txt), 'lines', txt.count('\n'))
    print('  HEAD:', txt[:300].replace('\n', ' | '))
    print('  TAIL:', txt[-300:].replace('\n', ' | '))
