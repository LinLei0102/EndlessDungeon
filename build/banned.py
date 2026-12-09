import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer('Banned', s))[:4]:
    print(repr(s[max(0,m.start()-160):m.start()+80]))
