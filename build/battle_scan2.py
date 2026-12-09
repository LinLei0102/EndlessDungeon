import json, re, subprocess
toks = json.loads(subprocess.check_output(['node', 'work/tokens.mjs', 'repo/assets/js/game.min.js']))
kw = re.compile(r'\b(Gain|killed|defeat|DPS|DPC|Floor|Chest|Reward|Slash|Crit|Boss|clear)\b', re.I)
bad = []
for t in toks:
    v = t['value']
    if re.search(r'[\u4e00-\u9fff]', v): continue
    if any(x in v for x in ('#', 'id=', 'class="', 'assets/', 'svg', '.jpg', 'var ', 'function', '=>')): continue
    body = re.sub(r'<[^>]*>', ' ', v).strip()
    if kw.search(body) and re.search(r'[a-z]{3,}\s+[a-z]{3,}', body):
        bad.append(body[:120])
uniq = sorted(set(bad))
print('REAL', len(uniq))
for v in uniq[:20]: print(' ', repr(v))
