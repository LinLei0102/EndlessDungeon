import re
o = open('repo/orig/constant.min.js', encoding='utf-8').read()
p = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
def types(s):
    i = s.find('masterShop')
    seg = s[i:i+2600]
    return re.findall(r'typeName: "([^"]*)"', seg), re.findall(r'unit: "([^"]*)"', seg)
print('ORIG types', sorted(set(types(o)[0])), 'units', sorted(set(types(o)[1])))
print('PATCH types', sorted(set(types(p)[0])), 'units', sorted(set(types(p)[1])))
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'typeName', j))[:8]:
    print('|', repr(j[max(0,m.start()-140):m.start()+90]))
