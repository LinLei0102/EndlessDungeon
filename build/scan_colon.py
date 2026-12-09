import re
h = open('repo/index.html', encoding='utf-8').read()
pat = re.findall(r'>([A-Za-z][A-Za-z ]{1,18} ?:)<', h)
print('html "X :" nodes:', sorted(set(pat)))
