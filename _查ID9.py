import re, json, urllib.request, urllib.parse, time
from pathlib import Path

QS = [
 "Hardy Tess of the dUrbervilles", "Hardy Jude the Obscure", "Hardy Return of the Native",
 "Hardy Mayor of Casterbridge", "Hardy Far from the Madding Crowd",
 "Cather My Antonia", "Cather One of Ours", "Cather Death Comes for the Archbishop",
 "London Martin Eden", "London White Fang", "London Iron Heel",
 "Sandburg Chicago Poems", "Sandburg Cornhuskers", "Sandburg Smoke and Steel",
 "Anderson Dark Laughter", "Anderson Horses and Men", "Anderson Winesburg Ohio",
 "Wells Food of the Gods", "Wells Sleeper Awakes", "Wells New Machiavelli",
 "Wells Love and Mr Lewisham", "Wells Wheels of Chance", "Wells Wonderful Visit",
 "Shaw Saint Joan", "Shaw Caesar and Cleopatra", "Shaw Back to Methuselah",
 "Chesterton Heretics", "Chesterton Everlasting Man", "Chesterton Flying Inn",
 "Kipling Puck of Pooks Hill", "Kipling Rewards and Fairies", "Kipling Stalky",
 "Bennett Clayhanger", "Bennett Hilda Lessways",
 "Gissing Henry Ryecroft", "Wharton Ethan Frome", "Wharton The Reef",
 "Forster Where Angels Fear to Tread", "Forster The Longest Journey",
 "Joyce Dubliners", "Butler Erewhon", "Maugham Of Human Bondage",
 "Dreiser Sister Carrie", "Sinclair The Jungle", "Galsworthy The Forsyte Saga",
 "Trollope Barchester Towers", "Brontë Wuthering Heights", "Eliot Middlemarch",
]

out = {}
for q in QS:
    url = "https://www.gutenberg.org/ebooks/search/?query=" + urllib.parse.quote(q)
    try:
        html = urllib.request.urlopen(url, timeout=30).read().decode("utf-8", "ignore")
    except Exception as e:
        out[q] = ["ERR " + str(e)]; time.sleep(0.6); continue
    hits = re.findall(r'/ebooks/(\d+)"[^>]*>.*?class="title">(.*?)</span>.*?class="subtitle">(.*?)</span>', html, re.S)
    res = []
    for i, t, a in hits[:3]:
        res.append("%s | %s | %s" % (i, re.sub(r'<[^>]+>', '', t).strip(), re.sub(r'<[^>]+>', '', a).strip()))
    out[q] = res
    time.sleep(0.5)

Path("_候选9.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in out.items():
    print("##", k)
    for r in v:
        print("   ", r)
