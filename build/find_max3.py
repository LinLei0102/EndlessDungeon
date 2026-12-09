import re
h = open('repo/index.html', encoding='utf-8').read()
for m in list(re.finditer('Max', h))[:8]:
    print('|', repr(h[max(0,m.start()-130):m.start()+60]))
print('count', h.count('Max'))
