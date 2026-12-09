import re
h = open('repo/index.html', encoding='utf-8').read()
for m in list(re.finditer('hero-orbs-title', h))[:3]:
    print('H|', repr(h[max(0,m.start()-160):m.start()+120]))
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer('hero-orbs-title', j))[:3]:
    print('J|', repr(j[max(0,m.start()-160):m.start()+120]))
