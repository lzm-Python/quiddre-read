# -*- coding: utf-8 -*-
import io, re, sys, html
src = r"C:\Users\Administrator\Doubao\chats\2026-12-18\new-chat-1\书库\原文\ru\_shinel.html"
t = io.open(src, 'rb').read().decode('cp1251', 'ignore')
i = t.find('</h2>')
print(repr(t[i:i + 1500]))
print('-----TAIL-----')
print(repr(t[-1500:]))
