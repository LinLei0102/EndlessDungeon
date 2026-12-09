import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ('Spirit Stone :&nbsp;', '灵石：'),
  ('Elite Fragment :&nbsp;', '精英碎片：'),
  ('Base DPS&nbsp;(+', '基础 DPS&nbsp;(+'),
  ('Ability Damage&nbsp;(+', '能力伤害&nbsp;(+'),
  ('Crit Chance&nbsp;(+', '暴击率&nbsp;(+'),
  ('Crit Damage&nbsp;(+', '暴击伤害&nbsp;(+'),
  ('Enhance Elite&nbsp;-&nbsp;', '强化精英&nbsp;-&nbsp;'),
  ('>Type :&nbsp;', '>类型：'),
  ('>Status :&nbsp;', '>状态：'),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new); print('x%d' % c, old[:26])
    else: print('MISS', old[:26])
open(p, 'w', encoding='utf-8', newline='').write(s)
