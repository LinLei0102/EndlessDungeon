import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
idx = [m.start() for m in re.finditer('Sell', j)]
print('total', len(idx))
for i in idx:
    seg = j[max(0,i-60):i+60]
    print(repr(seg))
