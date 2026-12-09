import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('appendCompanionDiv')
print(repr(j[max(0,i-600):i+900]))
