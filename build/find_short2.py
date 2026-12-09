import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for t in ['"Use"', '"Sell"', '"Gear"', "'Use'", "'Sell'"]:
    for m in list(re.finditer(re.escape(t), j))[:3]:
        print('|', t, '|', repr(j[max(0,m.start()-110):m.start()+70]))
