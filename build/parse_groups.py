# -*- coding: utf-8 -*-
import re, json

c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()

def labor_names():
    i = c.find('masterLabor')
    j = c.find('];', i)
    return re.findall(r'"([^"]+)"', c[i:j])

def pair_names(key):
    i = c.find(key)
    seg = c[i:i+7000]
    out = []
    for field in ('male','female'):
        m = re.search(field + r':\[([^\]]*)\]', seg)
        if m: out += re.findall(r'"([^"]+)"', m.group(1))
    return out

groups = {
  'masterLabor': labor_names(),
  'masterDwellers': pair_names('masterDwellers'),
  'masterArmy': pair_names('masterArmy'),
}
for k, v in groups.items():
    latin = [n for n in v if re.fullmatch(r"[A-Za-z][A-Za-z' -]*", n)]
    print(k, 'total', len(v), 'latin', len(latin), latin[:6])
json.dump({k: v for k, v in groups.items()}, open('work/name_groups.json','w',encoding='utf-8'), ensure_ascii=False)
