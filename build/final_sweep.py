import json, re, subprocess
tot = 0
out = []
for f in ['repo/assets/js/game.min.js', 'repo/assets/js/constant.min.js']:
    toks = json.loads(subprocess.check_output(['node', 'work/tokens.mjs', f]))
    for t in toks:
        v = t['value']
        if re.search(r'[\u4e00-\u9fff]', v): continue
        if any(x in v for x in ('#', 'id=', 'class="', 'assets/', '=>', 'function', 'var ')): continue
        body = re.sub(r'<[^>]*>', ' ', v).strip()
        words = re.findall(r"[A-Za-z][A-Za-z']{1,}", body)
        if len(words) >= 3 and re.search(r'\s', body):
            out.append(body[:100])
uniq = sorted(set(out))
print('ENGLISH SENTENCES', len(uniq))
for v in uniq[:20]: print(' ', repr(v))
