import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('var showModalItem')
print(j[i:i+2200])
