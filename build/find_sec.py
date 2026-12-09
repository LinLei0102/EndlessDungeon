import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('count', len(re.findall('Sec', j)))
for m in list(re.finditer('Sec', j))[:10]:
    print(repr(j[max(0,m.start()-100):m.start()+60]))
