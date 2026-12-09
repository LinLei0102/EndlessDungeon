import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
for m in list(re.finditer(r'>Stat<', s))[:3]:
    print('STAT ctx:', repr(s[max(0,m.start()-150):m.start()+60]))
pairs = [('>Adventure <span', '>冒险 <span'), ('>Stat<', '>属性<')]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new); print('x%d' % c, old)
open(p, 'w', encoding='utf-8', newline='').write(s)
