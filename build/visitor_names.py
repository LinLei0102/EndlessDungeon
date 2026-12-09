import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for n in ['Yongki','Mogly','Diane','Katy']:
    idx = [m.start() for m in re.finditer(r'"%s"' % n, c)]
    print(n, len(idx))
    for i in idx[:2]:
        print('   ', repr(c[max(0,i-160):i+60]))
