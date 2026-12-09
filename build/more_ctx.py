import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for k in ['each', 'Damage', 'Passive', 'Bartender']:
    print('== const', k, c.count(k), '| js', j.count(k))
i = c.find('masterBenefit')
print('BENEFIT DATA:', c[i:i+400] if i>0 else 'none')
for m in list(re.finditer(r'by ', j))[:3]:
    print('JS by|', repr(j[max(0,m.start()-90):m.start()+90]))
