p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
old = '"replaceText","owned"'
c = s.count(old)
if c:
    s = s.replace(old, '"replaceText","已拥有"')
open(p, 'w', encoding='utf-8', newline='').write(s)
print('owned refill x%d' % c)
