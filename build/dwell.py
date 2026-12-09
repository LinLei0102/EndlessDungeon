import re
p = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = p.find('masterDwellers')
print(p[i:i+400])
print('---- labor slice ----')
j = p.find('masterLabor')
print(p[j:j+300])
