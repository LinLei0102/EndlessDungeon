import re, json
o = open('repo/orig/constant.min.js', encoding='utf-8').read()
p = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
def block(s):
    i = s.find('masterDwellers')
    return s[i:i+6000]
def arrays(s):
    b = block(s)
    out = {}
    for key in ('male','female'):
        m = re.search(key + r':\[([^\]]*)\]', b)
        if m: out[key] = re.findall(r'"([^"]*)"', m.group(1))
    return out
ao, ap = arrays(o), arrays(p)
pairs = []
for k in ao:
    for x, y in zip(ao.get(k, []), ap.get(k, [])):
        if re.search(r'[\u4e00-\u9fff]', y):
            pairs.append((x, y))
print('cjk names', len(pairs))
for x, y in pairs[:15]: print(x, '->', y)
cur = json.load(open('work/protect.json', encoding='utf-8'))
for x, _ in pairs:
    if x not in cur: cur.append(x)
json.dump(cur, open('work/protect.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('protected', len(cur))
