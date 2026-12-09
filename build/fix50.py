p = 'repo/assets/js/constant.min.js'
c = open(p, encoding='utf-8').read()
n1 = c.count('"Earl"'); c = c.replace('"Earl"', '"厄尔"')
n2 = c.count('"Leaellynasaura"'); c = c.replace('"Leaellynasaura"', '"利林龙"')
open(p, 'w', encoding='utf-8', newline='').write(c)
print('Earl', n1, 'Leaellynasaura', n2)
import re
i = c.find('listBoss:'); j = c.find(']', i)
boss = re.findall(r'"([^"]+)"', c[i:j])
print('boss latin left:', [b for b in boss if re.fullmatch(r"[A-Za-z]+", b)])
