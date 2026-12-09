import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('const potion-material:', c.count('potion-material'))
i = j.find('var showItemList')
seg = j[i:i+1600]
print('ITEMLIST:', seg[:1200])
