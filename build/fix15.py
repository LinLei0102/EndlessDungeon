import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
for old, new in [('Total DPC： ', '总 DPC： '), ('>Total DPC<', '>总 DPC<')]:
    c = s.count(old)
    if c: s = s.replace(old, new); print('dpc x%d' % c, old)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('--- owned ---')
for m in list(re.finditer(r'owned', s, re.I))[:6]:
    print('|', repr(s[max(0,m.start()-120):m.start()+60]))
