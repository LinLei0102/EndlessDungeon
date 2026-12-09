import re, json
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
hits = []
for m in re.finditer(r'case\s*[\'"]([^\'"]*[\u4e00-\u9fff][^\'"]*)[\'"]', j):
    hits.append(('case', m.group(1), j[max(0,m.start()-60):m.start()].replace('\n',' ')[-60:]))
for m in re.finditer(r'[!=]==?\s*[\'"]([^\'"]*[\u4e00-\u9fff][^\'"]*)[\'"]', j):
    hits.append(('cmp', m.group(1), j[max(0,m.start()-60):m.start()].replace('\n',' ')[-60:]))
seen = set()
for kind, val, ctx in hits:
    k = (kind, val, ctx[-30:])
    if k in seen: continue
    seen.add(k)
print(len(seen))
for kind, val, ctx in list(seen)[:40]:
    print(kind, '|', val, '|', ctx)
