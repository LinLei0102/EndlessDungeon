import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
m = re.search(r'listName: \[([^\]]*)\]', c)
names = re.findall(r'"([^"]*)"', m.group(1))
print('first 6:', names[:6])
alls = re.findall(r'name:\s*"([^"]*)"', c)
en = sorted(set(n for n in alls if re.search(r'[A-Za-z]{2,}', n)))
print('english name fields:', len(en))
print(en[:80])
