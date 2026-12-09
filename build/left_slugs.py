import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for expr in ['partnerData.type.toLowerCase()', 'unlockArmy.currentType.toLowerCase()', 'highestUnlockPartner.status.toLowerCase()']:
    for m in list(re.finditer(re.escape(expr), j))[:4]:
        seg = j[max(0,m.start()-70):m.start()+40]
        print(expr[:22], '|', repr(seg))
