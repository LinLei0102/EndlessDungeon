import json, re, subprocess
toks = json.loads(subprocess.check_output(['node', 'work/tokens.mjs', 'repo/assets/js/game.min.js']))
kw = re.compile(r'\b(Gain|killed|defeat|Defeat|DPS|DPC|damage|Damage|Floor|floor|Chest|chest|Key|key|Reward|reward|Slash|Crit|critical|Boss|boss|clear|Clear)\b')
bad = []
for t in toks:
    v = t['value']
    if re.search(r'[\u4e00-\u9fff]', v): continue
    body = re.sub(r'<[^>]*>', ' ', v)
    if kw.search(body) and len(re.findall(r'[A-Za-z]{2,}', body)) >= 2:
        bad.append(v[:120])
uniq = sorted(set(bad))
print('CANDIDATES', len(uniq))
for v in uniq[:25]: print(' ', repr(v))
