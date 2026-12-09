import re, json
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = c.find('masterLabor')
seg = c[i:i+2600]
names = re.findall(r'"([^"]+)"', seg)
zh = [n for n in names if re.search(r'[\u4e00-\u9fff]', n)]
print('total', len(names), 'chinese', len(zh))
print(zh)
