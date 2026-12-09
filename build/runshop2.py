import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('var runShop')
seg = j[i:i+5200]
print(seg[1500:5200])
