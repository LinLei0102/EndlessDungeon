import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ('offlineDay+"\u7b2c"', 'offlineDay+"\u5929"'),
  ('offlineMin+"Min"', 'offlineMin+"\u5206"'),
  ('offlineSec+"Sec"', 'offlineSec+"\u79d2"'),
]
for old, new in pairs:
    c = s.count(old)
    print(('x%d ' % c) + old if c else ('MISS ' + old))
    if c: s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)