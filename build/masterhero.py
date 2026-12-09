import re
c = open('repo/orig/constant.min.js', encoding='utf-8').read()
i = c.find('masterHero')
seg = c[i:i+1200]
print(seg[:900])
print('--- heroLevel refs ---')
o = open('repo/orig/game.min.js', encoding='utf-8').read()
print('heroLevel count', o.count('heroLevel'))
for m in list(re.finditer(r'hero\.heroLevel', o))[:5]:
    print(repr(o[max(0,m.start()-80):m.start()+60]))
