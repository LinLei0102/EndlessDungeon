import re
p = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for key in ['masterLabor','masterArmy','masterPartner','masterGods','masterCompanion','masterPet','masterDwellers']:
    i = p.find(key)
    if i < 0: continue
    seg = p[i:i+3000]
    names = re.findall(r'"([^"]{2,20})"', seg)
    zh = [n for n in names if re.search(r'[\u4e00-\u9fff]', n)]
    print(key, 'sample', names[:6], 'cjk', len(zh), zh[:5])
