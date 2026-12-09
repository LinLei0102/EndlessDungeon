import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for n in ['Lamb','Marengo','Pandan','Pegasus','Pluto','Zhua','Yumi','Rue','Mogly']:
    m = re.search(r'name: "%s"' % re.escape(n), c)
    if m:
        print(n, '|', repr(c[max(0,m.start()-120):m.start()+80]))
