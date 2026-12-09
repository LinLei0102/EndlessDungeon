import re
c = open('repo/orig/constant.min.js', encoding='utf-8').read()
i = c.find('masterShop')
if i < 0:
    for k in ['arrayShop', 'shopData', 'masterBuy']:
        i = c.find(k)
        if i > 0: print('key', k); break
print(c[i:i+800])
