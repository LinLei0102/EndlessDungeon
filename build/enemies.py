import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
m = re.search(r'listName: \[([^\]]*)\]', c)
names = re.findall(r'"([^"]*)"', m.group(1))
en = [n for n in names if re.search(r'[A-Za-z]{2,}', n)]
print('total', len(names), 'still english', len(en))
print(en)
