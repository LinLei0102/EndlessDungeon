import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ('&nbsp;Enemy was killed. Gain ', ' 击杀敌人，获得 '),
  ('Total DPS： ', '总 DPS： '),
  ('" steal "', '" 窃取 "'),
  ('" convert "', '" 转化 "'),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new); print('log x%d' % c, old[:28])
    else: print('log MISS', old[:28])
open(p, 'w', encoding='utf-8', newline='').write(s)
print('--- tower log english ---')
for m in list(re.finditer(r'towerBattleLog (\+=|=) [^;]{0,110}', s))[:8]:
    print('|', repr(m.group(0)[:120]))
