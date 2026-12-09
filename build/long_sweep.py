import json, re, subprocess
def tokens(path):
    return json.loads(subprocess.check_output(['node', 'work/tokens.mjs', path]))
out = {}
for f in ['repo/assets/js/game.min.js', 'repo/assets/js/constant.min.js']:
    for t in tokens(f):
        v = t['value']
        if re.search(r'[\u4e00-\u9fff]', v): continue
        if not re.search(r'[A-Za-z]{3,}\s+[A-Za-z]{3,}\s+[A-Za-z]{3,}', v): continue
        if re.search(r'assets/|http|=>|function|var |\.svg', v): continue
        if len(v) < 50: continue
        out[v] = f.split('/')[-1]
print('LONG', len(out))
for k in sorted(out, key=len, reverse=True)[:25]:
    print('---', len(k), '|', k[:400].replace('\n', ' / '))
