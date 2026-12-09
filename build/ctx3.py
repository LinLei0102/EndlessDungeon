import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for pat in [r'Damage&nbsp;:', r'提升\'*\+?', r'Bartender', r'酒保']:
    for m in list(re.finditer(pat, j))[:3]:
        print(pat, '|', repr(j[max(0,m.start()-110):m.start()+80]))
    print()
print('--- const 酒保 ---')
for m in list(re.finditer('酒保', c))[:3]:
    print('C|', repr(c[max(0,m.start()-90):m.start()+60]))
