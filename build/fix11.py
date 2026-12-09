import re
p = 'repo/index.html'
s = open(p, encoding='utf-8').read()
n = 0
for old, new in [('Lv<span id="weapon-level">', 'Lv <span id="weapon-level">'),
                 ('Lv<span id="hero-level">', 'Lv <span id="hero-level">')]:
    c = s.count(old)
    if c: s = s.replace(old, new); n += c; print('html x%d' % c, old)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('total', n)
