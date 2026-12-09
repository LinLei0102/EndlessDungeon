import re
o = open('repo/orig/constant.min.js', encoding='utf-8').read()
for w in ['Earl','Hunter','Legend']:
    for m in re.finditer(r'"%s"' % w, o):
        print(w, '|', repr(o[max(0,m.start()-70):m.start()+30]))
