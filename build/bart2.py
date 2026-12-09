import re
h = open('repo/index.html', encoding='utf-8').read()
print('html Bartender:', h.count('Bartender'))
for m in list(re.finditer('Bartender', h))[:3]:
    print('H|', repr(h[max(0,m.start()-100):m.start()+60]))
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'equipmentType', j))[:5]:
    print('E|', repr(j[max(0,m.start()-80):m.start()+60]))
