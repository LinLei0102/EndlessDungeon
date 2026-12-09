import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
i = s.find('在您的')
print('CTX:', repr(s[max(0,i-120):i+90]))
old = "'恭喜，你获得了装备 '+equipmentName+'在您的'+storageType+'"
new = "'恭喜，你获得了 '+equipmentName+'，已放入'+((window.__zhStorage||{})[storageType]||storageType)+'"
c = s.count(old)
if c: s = s.replace(old, new)
print('replaced', c)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('left 在您的:', s.count('在您的'))