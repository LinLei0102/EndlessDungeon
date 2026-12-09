import re, json
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
m = json.load(open('work/name_zh.json', encoding='utf-8'))
print('Gaby in map:', m.get('Gaby'))
print('Gaby in constant:', c.count('"Gaby"'))
for mo in list(re.finditer('加比', c))[:4]:
    print('C|', repr(c[max(0,mo.start()-120):mo.start()+60]))
