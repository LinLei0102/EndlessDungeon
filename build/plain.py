import json, re, subprocess
def tokens(path):
    return json.loads(subprocess.check_output(['node', 'work/tokens.mjs', path]))
seen = {}
for f in ['repo/assets/js/game.min.js','repo/assets/js/constant.min.js']:
    for t in tokens(f):
        v = t['value']
        if '<' in v or '>' in v: continue
        if not re.search(r'[A-Za-z]{2,}\s+[A-Za-z]{2,}', v): continue
        if re.search(r'assets/|http|\.svg|\.png|function|=>', v): continue
        seen[v] = f.split('/')[-1]
print('untranslated plain literals:', len(seen))
for k, v in sorted(seen.items(), key=lambda kv: len(kv[0]))[:60]: print(len(k), '|', k[:110], '|', v)
h = open('repo/index.html', encoding='utf-8').read()
i = h.find('These Services do not address')
print('HTML children para:', repr(h[i:i+300]))
