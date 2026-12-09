import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = c.find('masterLabor'); j = c.find('];', i)
labor = re.findall(r'"([^"]+)"', c[i:j])
print('加比 in labor:', '加比' in labor)
print('labor sample tail:', labor[-12:])
