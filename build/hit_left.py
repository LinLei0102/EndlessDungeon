import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer('命中敌人', s))[:3]:
    print(repr(s[max(0,m.start()-160):m.start()+90]))
