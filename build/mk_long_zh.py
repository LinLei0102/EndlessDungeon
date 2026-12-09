import json, subprocess
pairs = json.load(open('work/long_pairs.json', encoding='utf-8'))
pairs[3][0] = "25 years later after the events of that bloody night."
pairs[5][0] = "25 years later after the events of that bloody night."
json.dump(pairs, open('work/long_pairs.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def tokens(path):
    return json.loads(subprocess.check_output(['node', 'work/tokens.mjs', path]))
cands = []
for f in ['repo/orig/game.min.js', 'repo/orig/constant.min.js']:
    for t in tokens(f):
        cands.append(t['raw'][1:-1])
markers = {3: 'prince', 5: 'All the monsters'}
out = {}
for idx, (prefix, lines) in enumerate(pairs):
    key = None
    for c in cands:
        if not c.startswith(prefix): continue
        mk = markers.get(idx)
        if mk and mk not in c: continue
        key = c; break
    if key is None:
        print('NOT FOUND', idx, prefix[:40]); continue
    out[key] = '\n'.join(lines).replace('\n', '\\n')
json.dump(out, open('work/long_zh.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('mapped', len(out))
