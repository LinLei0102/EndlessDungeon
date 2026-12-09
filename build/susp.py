import json, glob, re
D = {}
for f in sorted(glob.glob('work/zh/chunk_*.json')) + ['work/manual.json']:
    D.update(json.load(open(f, encoding='utf-8')))
sus = [(k,v) for k,v in D.items() if re.search(r'(?<![A-Za-z])[A-Za-z]{1,3}(?![A-Za-z])', v) and not re.search(r'DPC|DPS|HP|Exp|Lv|SSS|UTC|VIP|ID|Pc|Sec|Min|Max|OK|UTC', v)]
print('suspicious with short latin:', len(sus))
for k,v in sus[:40]: print(json.dumps(k,ensure_ascii=False)[:60], '->', json.dumps(v,ensure_ascii=False)[:60])
