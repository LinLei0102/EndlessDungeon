import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'["\']bartender["\']', j, re.I))[:8]:
    print('|', repr(j[max(0,m.start()-110):m.start()+60]))
