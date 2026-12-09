import re
c = open('repo/orig/constant.min.js', encoding='utf-8').read()
i = c.find('const masterTutorialStep')
items = re.findall(r"tooltip: '((?:[^'\\]|\\.)*)'", c[i:i+40000])
print(items[31])
