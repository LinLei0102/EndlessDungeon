import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'Lv', j))[:12]:
    seg = j[max(0,m.start()-70):m.start()+50]
    if 'Lv&nbsp;' in j[m.start()-6:m.start()+10] or 'Lv' in seg:
        print('|', repr(seg))
