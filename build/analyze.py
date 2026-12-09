import json, re, collections
d = json.load(open('work/inv_js.json', encoding='utf-8'))
u = d['uniq']
def cat(k):
    if '<' in k and '>' in k: return 'markup'
    if '%' in k or re.search(r'\{[a-z0-9]+\}', k): return 'pct'
    w = len(k.split())
    if w <= 1: return 'token'
    if w <= 3: return 'short'
    if w <= 8: return 'phrase'
    return 'long'
c = collections.Counter(cat(k) for k in u)
print(c)
for name in ['token','short','phrase','long','markup']:
    ks = sorted([k for k in u if cat(k)==name], key=lambda k: -u[k]['n'])[:18]
    print('###', name, len([k for k in u if cat(k)==name]))
    for k in ks:
        print(json.dumps(k)[:110], '| n=', u[k]['n'], '| ctx=', json.dumps(u[k]['ctx'][-50:])[:60])

print('=== constant.min.js only ===')
cs = sorted([k for k in u if u[k]['files']==['constant.min.js']], key=lambda k:-u[k]['n'])[:40]
for k in cs: print(json.dumps(k)[:120], u[k]['n'])