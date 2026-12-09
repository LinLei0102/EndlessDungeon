import re, json
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()

def labor():
    i = c.find('masterLabor'); j = c.find('];', i)
    return re.findall(r'"([^"]+)"', c[i:j])

def pair(key):
    i = c.find(key); seg = c[i:i+7000]
    out = []
    for f in ('male','female'):
        m = re.search(f + r':\[([^\]]*)\]', seg)
        if m: out += re.findall(r'"([^"]+)"', m.group(1))
    return out

for key, fn in (('masterLabor', labor), ('masterDwellers', lambda: pair('masterDwellers')), ('masterArmy', lambda: pair('masterArmy'))):
    names = fn()
    latin = [n for n in names if re.fullmatch(r"[A-Za-z][A-Za-z' -]*", n)]
    print(key, 'total', len(names), 'latin left', len(latin), latin[:5])
    print('   sample:', names[:8])
