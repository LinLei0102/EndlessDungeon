import json, re, subprocess
def tokens(path):
    return json.loads(subprocess.check_output(['node', 'work/tokens.mjs', path]))
res = []
for f in ['repo/assets/js/game.min.js', 'repo/assets/js/constant.min.js']:
    for t in tokens(f):
        v = t['value']
        if not re.search(r'[\u4e00-\u9fff]', v): continue
        body = re.sub(r'<[^>]*>', ' ', v)
        words = re.findall(r'[A-Za-z]{3,}', body)
        words = [w for w in words if w.lower() not in ('dpc','dps','hp','exp','lv','sss','vip','utc','id','pcs','sec','min','cookie','discord','kuro','kuropone','zykooo','img','src','class','span','div','href','title')]
        if len(words) >= 3 and ('*' in v or '<b>' in v or 'shop' in v or 'tower' in v or 'cave' in v):
            res.append((v[:110], words[:6]))
print('MIXED HELP', len(res))
for k, w in res[:12]: print(w, '|', k)
