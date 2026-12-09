import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [('-- Please Choose Ability --', '-- 请选择能力 --'),
         ('-- Please Choose Elite --', '-- 请选择精英 --'),
         ('-- Please Choose', '-- 请选择')]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new); print('option x%d' % c, old)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('left:', s.count('Please Choose'))
