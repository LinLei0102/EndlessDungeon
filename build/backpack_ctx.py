import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'backpack', j))[:10]:
    seg = j[max(0,m.start()-110):m.start()+70]
    if '背包' in seg: continue
    print('|', repr(seg))
