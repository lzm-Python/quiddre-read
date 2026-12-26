import io, json

t = io.open('原文/ru/_razgrom_full.txt', encoding='utf-8').read()
ru = t[90206:100725].strip()
io.open('原文/ru/毁灭_ru.txt', 'w', encoding='utf-8').write('РАЗГРОМ\n\n' + ru + '\n')

zh = io.open('译文/_毁灭_1.txt', encoding='utf-8').read().strip()
head = '毁灭\n\n〔苏〕亚历山大·法捷耶夫 著　Quiddre Read 译\n\n（1927 年首版 · 连载：已译第一章，共十七章）\n\n'
io.open('译文/毁灭.txt', 'w', encoding='utf-8').write(head + zh + '\n')

print('ru', len(ru), 'zh', len(zh))
