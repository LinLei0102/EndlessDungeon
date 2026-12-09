import re, json
h = open('repo/index.html', encoding='utf-8').read()
ids = set(re.findall(r'id="([^"]+)"', h))
orig = open('repo/orig/game.min.js', encoding='utf-8').read()
patched = open('repo/assets/js/game.min.js', encoding='utf-8').read()
diff = []
for i in sorted(ids):
    a = orig.count('"%s"' % i)
    b = patched.count('"%s"' % i)
    if a != b:
        diff.append((i, a, b))
print('ids total', len(ids), 'mismatched', len(diff))
for d in diff[:40]:
    print(d)
json.dump([d[0] for d in diff], open('work/broken_ids.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
