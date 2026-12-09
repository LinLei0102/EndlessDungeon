import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in ['H Coin', 'x Prestige', 'Prestige)']:
    print('==', pat, j.count(pat))
    for m in list(re.finditer(re.escape(pat), j))[:3]:
        print('   ', repr(j[max(0,m.start()-170):m.start()+80]))
