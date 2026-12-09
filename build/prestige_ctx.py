import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = j.find('确定要转生')
print('PRESTIGE', repr(j[max(0,i-260):i+260]))
for m in list(re.finditer(r'Yield', j))[:6]:
    print('YIELD', repr(j[max(0,m.start()-120):m.start()+90]))
for m in list(re.finditer(r'Orbs x', j)):
    print('ORBS', repr(j[m.start():m.start()+22]))
