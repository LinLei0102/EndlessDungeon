import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
i = s.find("case 'Orbs': case '灵珠':")
print(repr(s[i:i+420]))
old = 'hero.shopOrbsLevel = 1; componentAction("shop-desc-"+shopData.typeName.toLowerCase()'
print('count', s.count(old))
