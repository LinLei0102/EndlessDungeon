import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for t in ['Gear : ', 'Coin-package', 'partner=', 'Sell ', 'coin-package']:
    hits = list(re.finditer(re.escape(t), j))
    print('==', t, len(hits))
    for m in hits[:3]:
        print('    ', repr(j[max(0,m.start()-100):m.start()+70]))
