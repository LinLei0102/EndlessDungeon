import re, json
ATTR = re.compile(r'\b(title|placeholder|alt|aria-label)="([^"]*)"')
res = []
for path, label in (('repo/index.html','H'), ('repo/assets/js/game.min.js','J')):
    s = open(path, encoding='utf-8').read()
    for m in ATTR.finditer(s):
        v = m.group(2)
        if re.search(r'[A-Za-z]{2,}', v) and not re.search(r'[\u4e00-\u9fff]', v):
            res.append((label, m.group(1), v))
seen = {}
for label, k, v in res:
    seen.setdefault(v, set()).add(k)
print(len(seen))
for v in sorted(seen):
    print(json.dumps(v, ensure_ascii=False) + '   ' + ','.join(sorted(seen[v])))
