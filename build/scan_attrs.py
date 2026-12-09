import re, json, collections
ATTR = re.compile(r'\b(title|placeholder|alt|aria-label)="([^"]*)"')
def scan(path, label):
    s = open(path, encoding='utf-8').read()
    if label == 'js':
        s = re.sub(r'<script[\s\S]*?</script>', '', s)
    out = collections.Counter()
    for m in ATTR.finditer(s):
        v = m.group(2)
        if re.search(r'[A-Za-z]{2,}', v) and not re.search(r'[\u4e00-\u9fff]', v):
            out[(m.group(1), v)] += 1
    return out
h = scan('repo/index.html', 'html')
j = scan('repo/assets/js/game.min.js', 'js')
print('HTML attrs', len(h))
for (k, v), n in h.most_common(40): print('  H', k, '=', json.dumps(v, ensure_ascii=False)[:70])
print('JS attrs', len(j))
for (k, v), n in j.most_common(30): print('  J', k, '=', json.dumps(v, ensure_ascii=False)[:70])
json.dump({('H' if (k,v) in h else 'J') + ':' + k + '|' + v: n for (k,v), n in list(h.items())+list(j.items())}, open('work/attrs.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
