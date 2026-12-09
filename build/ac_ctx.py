import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('1st warning')
print(repr(j[max(0,i-150):i+320]))
