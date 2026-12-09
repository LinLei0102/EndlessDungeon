import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in re.finditer(r'shopOrbsLevel', j):
    print('|', repr(j[max(0,m.start()-150):m.start()+120]))
