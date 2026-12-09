import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ("'Max：'", "'最大：'"),
  ("'你的 '+storageString+'为空'", "'你的 '+(__zhStorage[storageString]||storageString)+' 为空'"),
  ("你的 '+storageString+'为空", "你的 '+(__zhStorage[storageString]||storageString)+' 为空"),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new); print('x%d' % c, old[:40])
    else: print('MISS', old[:40])
open(p, 'w', encoding='utf-8', newline='').write(s)
print('Max： left:', s.count('Max：'))
