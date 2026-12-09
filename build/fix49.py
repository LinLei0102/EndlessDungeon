import re, json
cp = 'repo/assets/js/constant.min.js'
c = open(cp, encoding='utf-8').read()
i = c.find('listBoss:'); j = c.find(']', i)
boss = re.findall(r'"([^"]+)"', c[i:j])
print('boss latin:', [b for b in boss if re.fullmatch(r"[A-Za-z' -]+", b)])
c = c.replace('"Echidna"', '"厄喀德那"')
open(cp, 'w', encoding='utf-8', newline='').write(c)
print('echidna ->', '厄喀德那' in c)
jp = 'repo/assets/js/game.min.js'
s = open(jp, encoding='utf-8').read()
pairs = [
  ('(restBossTimer/1000)+"s"', '(restBossTimer/1000)+"秒"'),
  ('(restTowerBossTimer/1000)+"s"', '(restTowerBossTimer/1000)+"秒"'),
  ('itemName+"s"', 'itemName'),
]
for old, new in pairs:
    n = s.count(old)
    if n: s = s.replace(old, new)
    print(('x%d ' % n if n else 'MISS ') + old)
open(jp, 'w', encoding='utf-8', newline='').write(s)
print('s left:', len(re.findall(r'\+"s"', s)))