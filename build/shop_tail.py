import re
o = open('repo/orig/constant.min.js', encoding='utf-8').read()
i = o.find('masterShop')
seg = o[i:i+4200]
print('types:', sorted(set(re.findall(r'typeName: "([^"]*)"', seg))))
print('units:', sorted(set(re.findall(r'unit: "([^"]*)"', seg))))
print('tail:', seg[2200:3200])
