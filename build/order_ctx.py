import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in ['的等级"+gradeEquipmentData', 'army. <br/>', '存档将被你的'+'']:
    for m in list(re.finditer(re.escape(pat), j))[:2]:
        print('|', repr(j[max(0,m.start()-220):m.start()+220]))
    print()
