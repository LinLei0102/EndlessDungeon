import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
print('--- SELL ---')
for m in list(re.finditer(r'>SELL<', j))[:4]:
    print(repr(j[max(0,m.start()-120):m.start()+40]))
print('--- Sec in constant ---')
for m in list(re.finditer(r'unit: "Sec"|"Sec"', c))[:5]:
    print(repr(c[max(0,m.start()-110):m.start()+60]))
print('--- automation help ---')
for m in list(re.finditer(r'will focus on unlock and upgrade highest elite', j))[:2]:
    print(repr(j[max(0,m.start()-700):m.start()+500]))
