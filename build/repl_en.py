import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
hits = []
for m in re.finditer(r'"replaceText"\s*,\s*"([^"]{1,24})"', j):
    v = m.group(1)
    if re.fullmatch(r'[A-Za-z][A-Za-z .:\-]*', v):
        hits.append(v)
from collections import Counter
c = Counter(hits)
print('distinct', len(c))
for k, n in c.most_common(20):
    print(' ', repr(k), n)
