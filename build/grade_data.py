import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = c.find('masterGradeEquipment')
print(c[i:i+500] if i>0 else 'none')
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'gradeEquipment\.forEach|for\(let i=0;i<gradeEquipment\.length', j))[:4]:
    print('|', repr(j[max(0,m.start()-160):m.start()+240]))
