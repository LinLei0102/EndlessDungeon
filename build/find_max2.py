import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in [r'Max\s*:', r'>Max', r'Max<', r'"Max']:
    for m in list(re.finditer(pat, j))[:4]:
        print(pat, '|', repr(j[max(0,m.start()-110):m.start()+60]))
