import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for key, span in (('masterLabor', 3000), ('masterDwellers', 6000), ('masterArmy', 4000)):
    i = c.find(key)
    names = re.findall(r'"([^"]+)"', c[i:i+span])
    latin = [n for n in names if re.fullmatch(r"[A-Za-z][A-Za-z' -]*", n)]
    print(key, 'latin left', len(latin), 'sample', names[:10])
