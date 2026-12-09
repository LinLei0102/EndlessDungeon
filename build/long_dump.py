import json, re, subprocess
def tokens(path):
    return json.loads(subprocess.check_output(['node', 'work/tokens.mjs', path]))
seen = []
for f in ['repo/assets/js/game.min.js', 'repo/assets/js/constant.min.js']:
    for t in tokens(f):
        v = t['value']
        if re.search(r'[\u4e00-\u9fff]', v): continue
        if not re.search(r'[A-Za-z]{3,}\s+[A-Za-z]{3,}\s+[A-Za-z]{3,}', v): continue
        if re.search(r'assets/|http|=>|function|var |\.svg|mailto', v): continue
        if len(v) < 50: continue
        seen.append(v)
seen = sorted(set(seen), key=len, reverse=True)
for i, v in enumerate(seen):
    print('#####', i, len(v))
    print(v.replace('\n', '<NL>'))
