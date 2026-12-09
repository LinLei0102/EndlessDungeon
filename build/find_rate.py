import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'金币 ?/秒|金币/秒', j))[:6]:
    print('|', repr(j[max(0,m.start()-260):m.start()+80]))
