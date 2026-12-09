import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('var timeNameFormat')
print('FN:', j[i:i+260])
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
print('appearance values:', sorted(set(re.findall(r'appearance: "([^"]*)"', c)))[:12])
print('Welcome Back:', j.count('Welcome Back'))
for m in list(re.finditer('Welcome Back', j))[:2]:
    print('  ', repr(j[max(0,m.start()-120):m.start()+80]))
