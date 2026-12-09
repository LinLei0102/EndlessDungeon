import re
h = open('repo/index.html', encoding='utf-8').read()
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('html ids with tavern:', [i for i in re.findall(r'id="([^"]+)"', h) if 'tavern' in i][:12])
for pat in [r'tavern-name', r'tavern-person', r'tavern-content']:
    for m in list(re.finditer(pat, j))[:2]:
        print(pat, '|', repr(j[max(0,m.start()-120):m.start()+100]))
