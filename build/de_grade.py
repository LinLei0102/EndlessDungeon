import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'的"', j))[:40]:
    seg = j[m.start():m.start()+80]
    if 'rade' in seg or 'Grade' in seg:
        print('|', repr(j[max(0,m.start()-140):m.start()+100]))
