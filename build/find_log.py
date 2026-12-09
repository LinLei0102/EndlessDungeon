import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in ['Enemy was killed', 'Total DPS']:
    print('==', pat, j.count(pat))
    for m in list(re.finditer(re.escape(pat), j))[:4]:
        print('   ', repr(j[max(0,m.start()-150):m.start()+90]))
