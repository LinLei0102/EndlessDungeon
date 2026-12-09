import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for key in ['masterCompanion','masterPartner']:
    i = c.find(key)
    seg = c[i:i+4000]
    names = re.findall(r'name:\s*"([^"]+)"', seg)
    latin = [n for n in names if re.search(r'[A-Za-z]', n)]
    print(key, 'total', len(names), 'latin', len(latin))
    print(latin)
