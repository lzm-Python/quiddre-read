import io, re
p = '推送到GitHub.py'
s = io.open(p, encoding='utf-8').read()
new = 'Quiddre Read：742 部；都德短篇选补《一局台球》；毁灭续译第七章《敌人》'
s = re.sub(r'"message": "[^"]*"', '"message": "' + new + '"', s)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')









