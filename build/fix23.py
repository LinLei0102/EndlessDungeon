import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ("'Adventure Slot : <span id=\"adventure-slot-'", "'宠物栏位：<span id=\"adventure-slot-'"),
  ("+ unlockZone.currSlot + '</span> 宠物栏位'", "+ unlockZone.currSlot + '</span>'"),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new); print('x%d' % c, old[:40])
    else: print('MISS', old[:40])
open(p, 'w', encoding='utf-8', newline='').write(s)
print('Adventure left:', len(re.findall('Adventure', s)))
for m in list(re.finditer('Adventure', s))[:3]:
    print('  ', repr(s[max(0,m.start()-60):m.start()+40]))
