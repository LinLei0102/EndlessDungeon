import json, re, subprocess, collections
D = {}
import glob
for f in sorted(glob.glob('work/zh/chunk_*.json')) + ['work/manual.json','work/manual2.json']:
    D.update(json.load(open(f, encoding='utf-8')))
def tokens(path):
    return json.loads(subprocess.check_output(['node', 'work/tokens.mjs', path]))
def role(src, s, e):
    before = src[max(0,s-24):s].rstrip()
    after = src[e:e+12].lstrip()
    if before.endswith('['): return 'index'
    if after.startswith(':'): return 'objkey'
    if re.search(r'(case|===|!==|==|!=|indexOf|startsWith|endsWith|includes|getElementById|querySelector|classList|addEventListener|hasClass|addClass|removeClass|toggleClass|attr|css)\(?\s*$', before): return 'logic'
    return 'display'
dual = set()
for f in ['repo/orig/game.min.js','repo/orig/constant.min.js']:
    src = open(f, encoding='utf-8').read()
    for t in tokens(f):
        v = t['value']
        if v in D and role(src, t['start'], t['end']) == 'logic':
            dual.add(v)
print('dual-role translated strings:', len(dual))
print(json.dumps(sorted(dual), ensure_ascii=False)[:3000])
json.dump(sorted(dual), open('work/dual.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
