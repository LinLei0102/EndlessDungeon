import re, collections
ATTR = re.compile(r'\b(title|placeholder|alt|aria-label)="([^"]*)"')
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
c = collections.Counter()
for m in ATTR.finditer(s):
    v = m.group(2)
    if re.search(r'[A-Za-z]{2,}', v) and not re.search(r'[\u4e00-\u9fff]', v):
        c[v] += 1
for v, n in c.most_common(): print(n, '|', v[:60])
