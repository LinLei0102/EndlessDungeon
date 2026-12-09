import re
h = open('repo/index.html', encoding='utf-8').read()
for m in list(re.finditer('获得金币', h))[:4]:
    print('G|', repr(h[max(0,m.start()-260):m.start()+200]))
print('Labor in html:', h.count('Labor'))
for m in list(re.finditer('Labor', h))[:3]:
    print('L|', repr(h[max(0,m.start()-120):m.start()+80]))
