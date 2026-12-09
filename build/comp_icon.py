import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('var showCompanionArea')
seg = j[i:i+2500]
for m in re.finditer(r'img src|showEquipmentIcon', seg):
    print('|', repr(seg[max(0,m.start()-120):m.start()+120]))
