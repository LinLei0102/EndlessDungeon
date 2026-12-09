import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer('storageString', j))[:10]:
    print('|', repr(j[max(0,m.start()-80):m.start()+50]))
