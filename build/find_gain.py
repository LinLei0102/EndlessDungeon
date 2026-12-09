import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer('获得金币', j))[:4]:
    print('|', repr(j[max(0,m.start()-300):m.start()+260]))
