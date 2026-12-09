import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for expr in ['partnerData.type.toLowerCase()','artifactData.type.toLowerCase()','artifact[i].type.toLowerCase()','unlockArmy.currentType.toLowerCase()','highestUnlockPartner.status.toLowerCase()','skillData.name.replace(" ","-").toLowerCase()']:
    n = j.count(expr)
    print(n, expr)
