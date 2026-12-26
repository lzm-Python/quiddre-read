# -*- coding: utf-8 -*-
import io
raw = open(r'C:\Users\ADMINI~1\AppData\Local\Temp\chehov_t10.html', 'rb').read()
h = raw.decode('cp1251', errors='replace')
print(h[258000:264300])
