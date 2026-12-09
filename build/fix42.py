import json
p = 'repo/assets/js/constant.min.js'
c = open(p, encoding='utf-8').read()
PAIRS = [('Rue','芸香'),('Clary','鼠尾草'),('Lavender','薰衣草'),('Valerian','缬草')]
for en, zh in PAIRS:
    old = 'name:"%s"' % en
    n = c.count(old)
    if n: c = c.replace(old, 'name:"%s"' % zh)
    print(en, '->', zh, n)
open(p, 'w', encoding='utf-8', newline='').write(c)
m = json.load(open('work/imgmap.json', encoding='utf-8'))
for en, zh in PAIRS:
    m.setdefault(zh, en.lower())
json.dump(m, open('work/imgmap.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
print('imgmap', len(m))