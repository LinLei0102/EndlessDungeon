import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer('你收到', j))[:6]:
    print('|', repr(j[max(0,m.start()-220):m.start()+200]))
