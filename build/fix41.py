import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ('"你没有足够的"+actionMaterialName+" to "+actionType.toLowerCase()+"装备"',
   '"你没有足够的 "+actionMaterialName+" 用于"+actionType+"装备"'),
  ("你的等级不足 '+enhanceLevelEquipmentData.maxLevel+' grade",
   "你的等级不足，需要 '+enhanceLevelEquipmentData.maxLevel+' 级"),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new)
    print(('x%d ' % c if c else 'MISS ') + old[:50])
# 兜底：再扫一遍 " to " 与 grade
print('to left:', len(re.findall(r'" to "', s)))
for m in list(re.finditer(r'grade', s))[:4]:
    seg = s[max(0,m.start()-60):m.start()+30]
    if 'gradeEquipment' not in seg and 'gradeId' not in seg:
        print('grade|', repr(seg))
open(p, 'w', encoding='utf-8', newline='').write(s)
