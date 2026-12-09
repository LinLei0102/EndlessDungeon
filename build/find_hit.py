import json, glob
files = sorted(glob.glob('work/zh/chunk_*.json')) + ['work/manual.json','work/manual2.json','work/manual3.json','work/manual4.json','work/attrs_zh.json','work/long_zh.json','work/tips_zh.json']
hits = 0
for f in files:
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    for k, v in d.items():
        if isinstance(v, str) and '命中敌人' in v:
            hits += 1
            print(f.split('/')[-1], '|', json.dumps(k, ensure_ascii=False)[:60], '->', json.dumps(v, ensure_ascii=False)[:80])
print('total', hits)
