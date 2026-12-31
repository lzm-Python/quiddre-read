# -*- coding: utf-8 -*-
import json, re, urllib.request
from pathlib import Path

ROOT = Path(r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库")
have = {x["id"] for x in json.loads((ROOT / "书目.json").read_text(encoding="utf-8"))}

BOOKS = [
    ("3300",  "An Inquiry into the Nature and Causes of the Wealth of Nations", "Adam Smith"),
    ("1228",  "On the Origin of Species By Means of Natural Selection", "Charles Darwin"),
    ("34901", "On Liberty", "John Stuart Mill"),
    ("6762",  "Politics: A Treatise on Government", "Aristotle"),
    ("15489", "Dream Psychology: Psychoanalysis for Beginners", "Sigmund Freud"),
    ("944",   "The Voyage of the Beagle", "Charles Darwin"),
    ("46333", "The Social Contract & Discourses", "Jean-Jacques Rousseau"),
    ("6688",  "The Mill on the Floss", "George Eliot"),
    ("153",   "Jude the Obscure", "Thomas Hardy"),
    ("122",   "The Return of the Native", "Thomas Hardy"),
    ("1322",  "Leaves of Grass", "Walt Whitman"),
    ("5658",  "Lord Jim", "Joseph Conrad"),
    ("215",   "The Call of the Wild", "Jack London"),
    ("1074",  "The Sea-Wolf", "Jack London"),
    ("541",   "The Age of Innocence", "Edith Wharton"),
]

CH = re.compile(r'^(CHAPTER|Chapter|ACT|Scene|BOOK|Book)\s+[IVXLC0-9]+[\.\s]')
BOOKP = re.compile(r'^(BOOK|Book|VOLUME|Volume|PART|Part|Part)\s+[IVXLC0-9]')
ROM = re.compile(r'\b[IVXLC]{1,6}\.')


def paragraphs(t):
    out = []
    for para in re.split(r'\n\s*\n', t):
        p = re.sub(r'[ \t]*\n[ \t]*', ' ', para).strip()
        p = re.sub(r'[ \t]+', ' ', p)
        if p:
            out.append(p)
    return out


def is_body(p):
    return len(p) > 40 and re.search(r'[.!?”"]$', p) and re.search(r'[a-z]{4}', p)


def split_head(paras):
    k = 0
    while k < min(60, len(paras)):
        p = paras[k]
        if is_body(p):
            break
        if re.search(r'\.(jpg|png)|bookcover', p, re.I):
            k += 1; continue
        if len(re.findall(r'(CHAPTER|Chapter|BOOK|Book|ACT)\s+[IVXLC0-9]', p)) >= 2:
            k += 1; continue
        if len(ROM.findall(p)) >= 3 and '.' not in p[-1:]:
            k += 1; continue
        if CH.match(p):
            c, j = 0, k
            while j < len(paras) and CH.match(paras[j]):
                c += 1; j += 1
            if c >= 3:
                k = j; continue
            if any(CH.match(x) for x in paras[k + 1: k + 4]):
                k += 1; continue
            break
        if p.startswith('CONTENTS') or p.startswith('Contents') or p.startswith('Table of Contents'):
            k += 1; continue
        if BOOKP.match(p):
            k += 1; continue
        if len(p) < 40 and not re.search(r'[.!?。！？]$', p):
            k += 1; continue
        letters = [ch for ch in p if ch.isalpha()]
        if letters:
            up = sum(1 for ch in letters if ch.isupper()) / len(letters)
            if up > 0.85 and '.' not in p and len(p) < 200:
                k += 1; continue
        break
    return k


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
    k = split_head(paras)
    return '\n\n'.join(paras[k:])


got = []
for gid, title, author in BOOKS:
    bid = "en-%s" % gid
    if bid in have:
        print("已有，跳过", bid); continue
    p = ROOT / "英文" / ("%s.txt" % gid)
    if not p.exists():
        try:
            raw = urllib.request.urlopen(
                'https://www.gutenberg.org/cache/epub/%s/pg%s.txt' % (gid, gid), timeout=300
            ).read().decode('utf-8', 'replace')
        except Exception as ex:
            print("dl fail", gid, ex); continue
    else:
        raw = p.read_text(encoding="utf-8")
    txt = clean(raw)
    c = len(re.sub(r'\s', '', txt))
    p.write_text(txt, encoding="utf-8", newline='\n')
    got.append([gid, title, author, c])
    print("%6s %-46s %8d | %s" % (gid, title[:44], c, txt[:110].replace("\n", " / ")))

json.dump(got, open(ROOT / "_新抓15b.json", 'w', encoding='utf-8'), ensure_ascii=False)
print("写出", len(got))
