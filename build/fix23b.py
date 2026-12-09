p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
old = 'Adventure Slot : '
c = s.count(old)
print('found', c)
if c: s = s.replace(old, '宠物栏位：')
open(p, 'w', encoding='utf-8', newline='').write(s)
print('left', s.count('Adventure Slot'))
