import re
c = open('repo/orig/constant.min.js', encoding='utf-8').read()
i = c.find('const masterTutorialStep')
seg = c[i:i+40000]
items = re.findall(r"tooltip: '((?:[^'\\]|\\.)*)'", seg)
print('total', len(items))
for n in range(32, len(items)):
    print('#####', n)
    print(items[n][:380])
