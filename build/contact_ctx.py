import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('mailto:')
print(repr(j[max(0,i-420):i+260]))
