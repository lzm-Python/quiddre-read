# -*- coding: utf-8 -*-
import io, re
raw = open(r'C:\Users\ADMINI~1\AppData\Local\Temp\toshishun_raw.html', 'rb').read()
h = raw.decode('cp932', errors='replace')
i = h.find('<div class="main_text">')
j = h.find('<div class="bibliographical_information">')
if j < 0:
    j = h.find('bibliographical')
seg = h[i:j]
seg = re.sub(r'<ruby>.*?</ruby>', lambda m: re.sub(r'<[^>]+>', '', m.group(0)).split('<rt>')[0] if '<rt>' not in m.group(0) else re.sub(r'<rt>.*?</rt>', '', re.sub(r'<[^>]+>', '', m.group(0))), seg, flags=re.S)
seg = re.sub(r'<br\s*/?>', '\n', seg)
seg = re.sub(r'<[^>]+>', '', seg)
seg = seg.replace('\u3000', '　')
seg = re.sub(r'\n{3,}', '\n\n', seg).strip()
# 去掉末尾注释段
k = seg.find('底本')
if k > 0:
    seg = seg[:k].strip()
io.open('原文/ja/_杜子春.txt', 'w', encoding='utf-8').write(seg + '\n')
print(len(seg))
print(seg[:300])
