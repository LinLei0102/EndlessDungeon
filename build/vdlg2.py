import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = c.find('masterPeopleDialog'); j = c.find('];', i)
names = re.findall(r'name:\s*"([^"]+)"', c[i:j])
print(names[:20])
print('latin left:', [x for x in names if re.fullmatch(r"[A-Za-z][A-Za-z' -]*", x)])
