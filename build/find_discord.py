import json, glob, re
D = {}
srcs = {}
for f in sorted(glob.glob('work/zh/chunk_*.json')) + ['work/manual.json']:
    d = json.load(open(f, encoding='utf-8'))
    for k,v in d.items():
        D[k]=v; srcs[k]=f
hits = [(k,v,f) for (k,v),f in [( (k,v), srcs[k]) for k,v in D.items()] if 'Di cord' in v or 'Discord' in v]
for k,v,f in hits[:20]: print(f, '|', json.dumps(k,ensure_ascii=False)[:60], '->', json.dumps(v,ensure_ascii=False)[:60])
print('---- html occurrences')
s = open('repo/index.html', encoding='utf-8').read()
for m in re.finditer('Di cord|Discord', s):
    print(s[max(0,m.start()-60):m.start()+40].replace(chr(10),' '))
