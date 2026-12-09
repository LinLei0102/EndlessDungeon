import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in [r'Labor:\s', r'World:\s', r'laborName', r'worldName']:
    for m in list(re.finditer(pat, j))[:3]:
        print(pat, '|', repr(j[max(0,m.start()-130):m.start()+60]))
