import re
h = open('repo/index.html', encoding='utf-8').read()
for m in list(re.finditer('总产出', h))[:3]:
    print(repr(h[max(0,m.start()-220):m.start()+80]))
