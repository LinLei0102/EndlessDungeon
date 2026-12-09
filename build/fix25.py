import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
 ('item.status === "训练"', '(item.status === "训练" || item.status === "Training")'),
 ('item.status == "阵亡"', '(item.status == "阵亡" || item.status === "Died")'),
 ('item.itemType == "灵珠"', '(item.itemType == "灵珠" || item.itemType === "orbs")'),
 ('item.itemType === "灵珠"', '(item.itemType === "灵珠" || item.itemType === "orbs")'),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new); print('x%d' % c, old[:34])
    else: print('MISS', old[:34])
open(p, 'w', encoding='utf-8', newline='').write(s)
