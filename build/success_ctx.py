import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'Success', j))[:8]:
    print('|', repr(j[max(0,m.start()-160):m.start()+80]))
