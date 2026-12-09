import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('skill-automation-unlock-div')
print(repr(j[i:i+900]))
