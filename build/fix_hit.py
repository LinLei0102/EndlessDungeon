import json, glob
files = ['work/zh/chunk_3.json', 'work/tips_zh.json']
total = 0
for f in files:
    d = json.load(open(f, encoding='utf-8'))
    n = 0
    for k, v in list(d.items()):
        if isinstance(v, str) and '命中敌人' in v:
            d[k] = v.replace('命中敌人', '攻击敌人'); n += 1
    json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f, 'changed', n); total += n
print('total', total)
