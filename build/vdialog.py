import re, json
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for n in ['Yongki','Mogly','Oscar','Laura','Luca','Katy','Diane','Tasya']:
    print(n, c.count('"%s"' % n))
i = c.find('masterPeopleDialog'); j = c.find('];', i)
names = re.findall(r'name:\s*"([^"]+)"', c[i:j])
print('sample:', names[:12])
print('latin left:', [x for x in names if re.fullmatch(r"[A-Za-z][A-Za-z' -]*", x)])
