import json, re, subprocess
def tokens(path):
    return json.loads(subprocess.check_output(['node', 'work/tokens.mjs', path]))
res = {}
for f in ['repo/assets/js/game.min.js', 'repo/assets/js/constant.min.js']:
    for t in tokens(f):
        v = t['value']
        if not re.search(r'[\u4e00-\u9fff]', v): continue
        # strip tags & attributes
        s = re.sub(r'<[^>]*>', ' ', v)
        s = re.sub(r'[\u4e00-\u9fff]', '', s)
        words = re.findall(r'[A-Za-z]{3,}', s)
        words = [w for w in words if w.lower() not in ('dpc','dps','hp','exp','lv','sss','vip','utc','id','pcs','sec','min','cookie','discord','kuro','kuropone','zykooo','x1','x2','x3')]
        if len(words) >= 3:
            res[v[:120]] = words[:8]
print('MIXED literals', len(res))
for k, w in list(res.items())[:25]: print(w, '|', k)
