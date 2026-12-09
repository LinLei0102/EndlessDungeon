import json, glob, re
D = {}
for f in sorted(glob.glob('work/zh/chunk_*.json')) + ['work/manual.json','work/manual2.json','work/manual3.json','work/manual4.json','work/attrs_zh.json','work/long_zh.json','work/tips_zh.json','work/names_zh.json']:
    try: D.update(json.load(open(f, encoding='utf-8')))
    except Exception: pass
for k, v in D.items():
    if isinstance(v, str) and ('确定要转生' in v or 'Orbs x' in k or v == 'Yield'):
        print(json.dumps(k, ensure_ascii=False)[:70], '->', json.dumps(v, ensure_ascii=False)[:80])
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('(+')
print('CARD', repr(j[max(0,i-260):i+120]) if i>0 else 'none')
