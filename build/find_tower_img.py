import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in [r"towerName\.toLowerCase\(\)\.split\(' '\)\.join\('-'\)", r"materialData\.name\.toLowerCase\(\)", r"\.name\.toLowerCase\(\)"]:
    for m in list(re.finditer(pat, j))[:5]:
        print(pat[:20], '|', repr(j[max(0,m.start()-110):m.start()+60]))
