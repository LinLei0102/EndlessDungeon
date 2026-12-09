import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'Sell ', j))[:8]:
    print('SELL|', repr(j[max(0,m.start()-140):m.start()+60]))
print('======')
for m in list(re.finditer(r'Gear', j))[:8]:
    print('GEAR|', repr(j[max(0,m.start()-120):m.start()+60]))
