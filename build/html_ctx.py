import re
h = open('repo/index.html', encoding='utf-8').read()
for t in ['Please check in your', 'This is your Temple', 'Show gods &amp; goddess area', 'Show gods & goddess area']:
    for m in list(re.finditer(re.escape(t), h))[:2]:
        print('|', t, '|', repr(h[max(0,m.start()-220):m.start()+200]))
