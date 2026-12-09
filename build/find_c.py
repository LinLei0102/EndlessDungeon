import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for pat in ['Sell', 'Use', 'Gear']:
    for m in list(re.finditer(pat, c))[:3]:
        print(pat, '|', repr(c[max(0,m.start()-120):m.start()+60]))
