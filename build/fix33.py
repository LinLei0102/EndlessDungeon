import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ('&nbsp;Success steal ', ' 窃取成功 '),
  ('Success steal ', '窃取成功 '),
  ('Success convert ', '转化成功 '),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new); print('x%d' % c, old)
    else: print('MISS', old)
open(p, 'w', encoding='utf-8', newline='').write(s)

print('--- 日志字面量英文 ---')
j = s
for m in re.finditer(r'dungeonBattleLog\s*(?:\+?=)\s*(.{0,200}?);', j, re.S):
    seg = m.group(1)
    txt = ''.join(a or b for a, b in re.findall(r"'([^']*)'|\"([^\"]*)\"", seg))
    body = re.sub(r'<[^>]*>', ' ', txt)
    words = [w for w in re.findall(r'[A-Za-z]{3,}', body) if w.lower() not in ('nbsp','img','src','class','image','size')]
    if words:
        print(' ', words, '|', txt[:70])
