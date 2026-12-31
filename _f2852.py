import json,re
p="英文/2852.txt"
t=open(p,encoding="utf-8").read()
i=t.find("Mr. Sherlock Holmes, who was usually very late")
print("idx",i)
if i>0:
    t=t[i:]
    open(p,"w",encoding="utf-8").write(t)
b=json.load(open("书目.json",encoding="utf-8"))
for x in b:
    if x["id"]=="en-2852":
        c=len(re.sub(r"\s","",t)); x["chars"]=c; x["parts"][0]["chars"]=c
json.dump(b,open("书目.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(t[:80].replace("\n","|"))
