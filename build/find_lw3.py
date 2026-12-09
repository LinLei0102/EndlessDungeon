import re
o = open('repo/orig/game.min.js', encoding='utf-8').read()
for pat in [r'Labor:', r'World:', r'"Labor"', r'"World"']:
    for m in list(re.finditer(pat, o))[:3]:
        print(pat, '|', repr(o[max(0,m.start()-140):m.start()+70]))
