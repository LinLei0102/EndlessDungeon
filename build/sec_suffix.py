import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'\+"s"|\+"s"', j))[:10]:
    print('|', repr(j[max(0,m.start()-130):m.start()+50]))
print('count', len(re.findall(r'\+"s"', j)))
