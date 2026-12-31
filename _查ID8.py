import re, json, urllib.request, urllib.parse, time
from pathlib import Path

QS = [
 "Wells First Men in the Moon", "Wells Tono-Bungay", "Wells History of Mr Polly",
 "Wells Modern Utopia", "Wells Love and Mr Lewisham", "Wells New Machiavelli",
 "Wells Ann Veronica", "Wells Kipps", "Wells Sleeper Awakes", "Wells Food of the Gods",
 "Chesterton Man Who Was Thursday", "Chesterton Ball and the Cross", "Chesterton Manalive",
 "Chesterton Man Who Knew Too Much", "Chesterton Club of Queer Trades", "Chesterton Napoleon of Notting Hill",
 "Chesterton Orthodoxy", "Chesterton Heretics", "Chesterton Everlasting Man",
 "Shaw Pygmalion", "Shaw Man and Superman", "Shaw Major Barbara", "Shaw Candida", "Shaw Arms and the Man",
 "Shaw Saint Joan", "Shaw Mrs Warren's Profession", "Shaw Heartbreak House", "Shaw Devil's Disciple",
 "Stoker Lair of the White Worm", "Stoker Jewel of Seven Stars", "Stoker Mystery of the Sea",
 "Stoker Lady of the Shroud", "Stoker The Man", "Leroux Phantom of the Opera",
 "Leroux Mystery of the Yellow Room", "Dreiser American Tragedy", "Lewis Arrowsmith",
 "Lewis Elmer Gantry", "Lewis Dodsworth", "Anderson Dark Laughter", "Sandburg Chicago Poems",
 "Sandburg Smoke and Steel", "Eliot Waste Land", "Fitzgerald Tender Is the Night",
 "Wharton House of Mirth", "Wharton Age of Innocence", "Wharton Summer", "Hemingway In Our Time",
 "Cather My Antonia", "Cather Song of the Lark", "London Martin Eden", "London Sea-Wolf",
 "Conrad Heart of Darkness", "Hardy Tess of the dUrbervilles", "Galsworthy Strife",
 "Synge Playboy of the Western World", "O'Neill Anna Christie", "O'Neill Emperor Jones",
]

out = {}
for q in QS:
    url = "https://www.gutenberg.org/ebooks/search/?query=" + urllib.parse.quote(q)
    try:
        html = urllib.request.urlopen(url, timeout=30).read().decode("utf-8", "ignore")
    except Exception as e:
        out[q] = ["ERR " + str(e)]
        time.sleep(0.6)
        continue
    hits = re.findall(r'/ebooks/(\d+)"[^>]*>.*?class="title">(.*?)</span>.*?class="subtitle">(.*?)</span>', html, re.S)
    res = []
    for i, t, a in hits[:3]:
        res.append("%s | %s | %s" % (i, re.sub(r'<[^>]+>', '', t).strip(), re.sub(r'<[^>]+>', '', a).strip()))
    out[q] = res
    time.sleep(0.5)

Path("_候选8.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in out.items():
    print("##", k)
    for r in v:
        print("   ", r)
