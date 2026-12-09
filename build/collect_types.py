import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
vals = sorted(set(re.findall(r'collectCoin\(\s*"([^"]*)"', j)))
print('types:', vals)
