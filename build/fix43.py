import re
jp = 'repo/assets/js/game.min.js'
s = open(jp, encoding='utf-8').read()
old1 = 'case "ingredient": case "coin-package": case "orbs-package": case "ticket": case "time-buff": case "stat-buff": case "tower-buff":'
new1 = 'case "potion-material": case "ingredient": case "coin-package": case "orbs-package": case "ticket": case "time-buff": case "stat-buff": case "tower-buff":'
c1 = s.count(old1)
if c1: s = s.replace(old1, new1)
print('modal case', c1)
old2 = 'case "ingredient": if(storageType=="warehouse"){ if(unlockItem.refillHP != undefined)useOrEquipDesc'
new2 = 'case "potion-material": case "ingredient": if(storageType=="warehouse"){ if(unlockItem.refillHP != undefined)useOrEquipDesc'
c2 = s.count(old2)
if c2: s = s.replace(old2, new2)
print('itemlist case', c2)
open(jp, 'w', encoding='utf-8', newline='').write(s)
cp = 'repo/assets/js/constant.min.js'
c = open(cp, encoding='utf-8').read()
n = len(re.findall(r'name:\s*"Rue"', c))
c = re.sub(r'name:\s*"Rue"', 'name:"芸香"', c)
open(cp, 'w', encoding='utf-8', newline='').write(c)
print('Rue', n)