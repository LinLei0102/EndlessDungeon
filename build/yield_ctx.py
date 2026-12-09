import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer('Yield&nbsp;', s))[:3]:
    print(repr(s[max(0,m.start()-140):m.start()+90]))
