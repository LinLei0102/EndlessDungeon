import re
o = open('repo/orig/constant.min.js', encoding='utf-8').read()
i = o.find('masterShop')
print('ORIG DATA:', o[i:i+2200])
print('---- other arrays ----')
for k in ['shopInstant','instantShop','masterShopInstant']:
    j2 = o.find(k)
    if j2 > 0: print(k, o[j2:j2+400])
