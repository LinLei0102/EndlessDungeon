import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('count', j.count('hero-level'))
for m in list(re.finditer('hero-level', j))[:8]:
    print('|', repr(j[max(0,m.start()-180):m.start()+140]))
