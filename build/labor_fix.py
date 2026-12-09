import re, json
o = open('repo/orig/constant.min.js', encoding='utf-8').read()
p = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
def arr(s):
    i = s.find('masterLabor')
    return re.findall(r'"([^"]+)"', s[i:i+2600])
a, b = arr(o), arr(p)
pairs = [(x, y) for x, y in zip(a, b) if re.search(r'[\u4e00-\u9fff]', y)]
print(len(pairs))
for x, y in pairs: print(x, '->', y)
prot = [x for x, y in pairs]
cur = json.load(open('work/protect.json', encoding='utf-8'))
for x in prot:
    if x not in cur: cur.append(x)
json.dump(cur, open('work/protect.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print('protected now', len(cur))
