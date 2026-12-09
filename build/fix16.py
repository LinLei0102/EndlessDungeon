import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
c = s.count('ownedText = "owned"')
s = s.replace('ownedText = "owned"', 'ownedText = "已拥有"')
print('owned x%d' % c)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('--- Text/String literals ---')
seen = set()
for m in re.finditer(r'\b(\w*(?:Text|String|Label|Name\w*))\s*=\s*"([^"]{2,40})"', s):
    v = m.group(2)
    if re.fullmatch(r'[A-Za-z][A-Za-z .:\-]{1,39}', v) and v not in seen:
        seen.add(v)
        print(' ', m.group(1), '=', repr(v))
