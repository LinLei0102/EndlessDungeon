p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ('">1 Pc</label>', '">1 个</label>'),
  ('1+" Pc"', '1+" 个"'),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new)
    print(('x%d ' % c if c else 'MISS ') + old)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('Pc left:', s.count('Pc'))
