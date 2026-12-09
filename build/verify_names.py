import re
p = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = p.find('masterLabor'); print('labor:', re.findall(r'"([^"]*)"', p[i:i+400])[:8])
i2 = p.find('masterDwellers'); seg = p[i2:i2+800]
print('dwellers cjk:', len([n for n in re.findall(r'"([^"]*)"', seg) if re.search(r'[\u4e00-\u9fff]', n)]))
for w in ['猎人','传说','箱子','阿波罗']:
    print(w, p.count(w))
for m in list(re.finditer(r'name: "[^"]*"', p))[:0]: pass
j = re.search(r'name: "[^"]*Hunter[^"]*"|name: "猎人"', p)
print('hunter entry:', j.group(0) if j else 'none')
k = re.search(r'name: "[^"]*Legend[^"]*"|name: "传说"', p)
print('legend entry:', k.group(0) if k else 'none')
