import re
c = open('repo/orig/constant.min.js', encoding='utf-8').read()
i = c.find('masterLabor')
print(c[i:i+700])
