import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()

def arr(key, span=4000):
    i = c.find(key)
    return re.findall(r'"([^"]+)"', c[i:i+span])

labor = arr('masterLabor', 3500)
i = c.find('masterDwellers')
dw = re.findall(r'"([^"]+)"', c[i:i+6000])
i2 = c.find('masterArmy')
ar = re.findall(r'"([^"]+)"', c[i2:i2+4000])
latin = set(n for n in labor+dw+ar if re.fullmatch(r"[A-Za-z][A-Za-z' -]*", n))
print('labor', len(labor), 'dwellers', len(dw), 'army', len(ar))
print('unique latin', len(latin))
print(sorted(latin)[:40])
