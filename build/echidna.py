import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('Echidna const:', c.count('Echidna'), '| js:', j.count('Echidna'))
for m in list(re.finditer('Echidna', c))[:2]:
    print('C|', repr(c[max(0,m.start()-200):m.start()+80]))
for m in list(re.finditer(r'"\+.*?"s"|\+ ?"s"', j))[:6]:
    print('S|', repr(j[max(0,m.start()-120):m.start()+60]))
