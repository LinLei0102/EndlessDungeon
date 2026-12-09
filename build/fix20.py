import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
old = '"功能。要查看你的"+firstLetterFormat(newFeature,"uppercase")+"?"'
new = '"功能。要查看你的"+firstLetterFormat(newFeature,"uppercase")+"？"'
c = s.count(old)
print('qmark', c)
if c: s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
