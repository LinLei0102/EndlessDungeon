import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('var showWarehouseArea')
seg = j[i:i+3000]
print(seg[:3000])
