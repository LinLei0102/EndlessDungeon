import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i1 = j.find('var firstLetterFormat')
i2 = j.find('var showEquipmentIcon')
print('firstLetterFormat at', i1, 'showEquipmentIcon at', i2)
print(repr(j[i1:i1+300]))
for m in list(re.finditer(r'"Sell "|\x27Sell \x27|\+" ?Sell', j))[:5]:
    print('SELL:', repr(j[max(0,m.start()-120):m.start()+80]))
