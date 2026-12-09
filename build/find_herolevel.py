import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'"hero-level"', j))[:8]:
    print('|', repr(j[max(0,m.start()-200):m.start()+160]))
