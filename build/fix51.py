import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ("'Entry : ", "'次数："),
  ("'Bonus Coin : ", "'金币收益："),
  ("'Exp Gain : ", "'经验收益："),
  ("'Exp : ", "'经验："),
  ("'Lv ", "'Lv "),
]
for old, new in pairs:
    n = s.count(old)
    if n and old != new: s = s.replace(old, new)
    if old != new: print(('x%d ' % n if n else 'MISS ') + old)
open(p, 'w', encoding='utf-8', newline='').write(s)

print('--- 仍存的英文标签 ---')
seen = set()
for m in re.finditer(r"'\s*([A-Z][A-Za-z]+(?: [A-Z][A-Za-z]+){0,2})\s*: ", s):
    v = m.group(1)
    if v in seen: continue
    seen.add(v)
    print(' ', v)
print('total', len(seen))
