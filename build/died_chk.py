import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer('阵亡', j))[:5]:
    print('|', repr(j[max(0,m.start()-90):m.start()+50]))
