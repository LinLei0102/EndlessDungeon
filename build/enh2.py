import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'upgradeBonusPercentage|enhanceBonusPercentage', j))[:6]:
    print('|', repr(j[max(0,m.start()-180):m.start()+160]))
