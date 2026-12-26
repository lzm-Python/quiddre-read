import io,re
t=io.open(r"原文/ru/_futlyar_raw.html",encoding="utf-8").read()
i=t.find("На самом краю")
j=t.find("ПРИМЕЧАНИЯ")
if j<0: j=len(t)
b=t[i:j]
b=re.sub(r"<br\s*/?>","\n",b)
b=re.sub(r"<[^>]+>","",b)
b=b.replace("&nbsp;"," ").replace("&quot;",'"').replace("&laquo;","«").replace("&raquo;","»").replace("&mdash;","--")
b=b.replace("\r","")
lines=[re.sub(r"\s+"," ",x).strip() for x in b.split("\n")]
lines=[x for x in lines if x]
b="\n\n".join(lines)
io.open(r"原文/ru/_futlyar.txt","w",encoding="utf-8").write(b)
print(len(b), len(lines))
