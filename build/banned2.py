import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('Banned count', len(re.findall('Banned', s)))
for m in list(re.finditer('Banned', s))[:2]:
    print(repr(s[max(0,m.start()-90):m.start()+60]))
