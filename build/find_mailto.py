import re
h = open('repo/index.html', encoding='utf-8').read()
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for label, s in (('index.html', h), ('game.min.js', j)):
    for m in re.finditer(r'mailto', s):
        print(label, '|', repr(s[max(0,m.start()-120):m.start()+90]))
