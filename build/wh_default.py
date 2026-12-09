import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('var showWarehouseArea')
seg = j[i:i+9000]
k = seg.find('default:')
print(seg[max(0,k-300):k+700])
