import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
pat = re.compile(r'\+\s*"([^"]{0,6})的([^"]{0,8})"')
seen = set()
for m in pat.finditer(s):
    k = m.group(0)
    if k in seen: continue
    seen.add(k)
    print('|', repr(s[max(0,m.start()-60):m.start()+40]))
print('distinct', len(seen))
