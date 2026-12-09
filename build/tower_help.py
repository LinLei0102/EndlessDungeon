import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('total tower damage')
print(repr(j[max(0,i-260):i+700]))
