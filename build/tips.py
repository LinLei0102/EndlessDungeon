import re
c = open('repo/orig/constant.min.js', encoding='utf-8').read()
i = c.find('const masterTutorialStep')
seg = c[i:i+24000]
items = re.findall(r"tooltip: '((?:[^'\\]|\\.)*)'", seg)
print('tooltips', len(items))
for n, t in enumerate(items):
    print('#####', n)
    print(t.replace('\n', ' ')[:400])
