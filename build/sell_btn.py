import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('let sellIcon = "gear"')
print(repr(j[i:i+700]))
