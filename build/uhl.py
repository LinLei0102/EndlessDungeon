import re
o = open('repo/orig/game.min.js', encoding='utf-8').read()
print('calls', len(re.findall(r'updateHeroLevel\(\)', o)))
for m in list(re.finditer(r'updateHeroLevel\(\)', o))[:6]:
    print('|', repr(o[max(0,m.start()-90):m.start()+40]))
