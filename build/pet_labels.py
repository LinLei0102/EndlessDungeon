import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in ['Entry', 'Bonus Coin', 'Exp Gain']:
    for m in list(re.finditer(pat, j))[:3]:
        print(pat, '|', repr(j[max(0,m.start()-160):m.start()+120]))
    print()
