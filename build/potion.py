import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer('potion-material', j))[:6]:
    print('|', repr(j[max(0,m.start()-160):m.start()+200]))
print('count', j.count('potion-material'))
