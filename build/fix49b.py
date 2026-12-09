p = 'repo/assets/js/constant.min.js'
c = open(p, encoding='utf-8').read()
for en, zh in [("Earl","厄尔"),("Leaellynasaura","利林龙")]:
    old = '"%s"' % en
    n = c.count(old)
    if n: c = c.replace(old, '"%s"' % zh)
    print(en, '->', zh, n)
open(p, 'w', encoding='utf-8', newline='').write(c)
import re
i = c.find('listBoss:'); j = c.find(']', i)
boss = re.findall(r'"([^"]+)"', c[i:j])
print('boss latin left:', [b for b in boss if re.fullmatch(r"[A-Za-z' -]+", b)])
