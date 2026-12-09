import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'[Bb]artender', c))[:6]:
    print('C|', repr(c[max(0,m.start()-70):m.start()+50]))
print('--- js ---')
for m in list(re.finditer(r'[Bb]artender', j))[:6]:
    print('J|', repr(j[max(0,m.start()-70):m.start()+50]))
print('--- people data ---')
i = c.find('masterPeople')
print(c[i:i+300] if i>0 else 'none')
