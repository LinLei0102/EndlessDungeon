import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
h = open('repo/index.html', encoding='utf-8').read()
print('要塞 js/html:', j.count('要塞'), h.count('要塞'))
print('堡垒 js/html:', j.count('堡垒'), h.count('堡垒'))
for m in list(re.finditer('要塞', j))[:3]:
    print('F|', repr(j[max(0,m.start()-160):m.start()+90]))
for m in list(re.finditer('Lv', h))[:6]:
    print('H|', repr(h[max(0,m.start()-80):m.start()+50]))
