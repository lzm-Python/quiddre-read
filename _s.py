import json
b=json.load(open("书目.json",encoding="utf-8"))
for x in b:
    if x.get("id")=="en-64317":
        print(json.dumps(x,ensure_ascii=False,indent=1))
