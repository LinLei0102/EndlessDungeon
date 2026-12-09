import re
o = open('repo/orig/game.min.js', encoding='utf-8').read()
for m in list(re.finditer('hero-level', o))[:4]:
    print('O|', repr(o[max(0,m.start()-160):m.start()+120]))
p = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer('hero-level', p))[:4]:
    print('P|', repr(p[max(0,m.start()-160):m.start()+120]))
