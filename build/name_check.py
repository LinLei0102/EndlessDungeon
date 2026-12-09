import re
o = open('repo/orig/constant.min.js', encoding='utf-8').read()
for w in ['Beginner','Novice','Newbie','Earl','Uber','Brahma','Dinar','Temperance','Hortensia','Cut','Flo','Gea']:
    idx = [m.start() for m in re.finditer(r'"%s"' % w, o)]
    print(w, len(idx))
    if len(idx) > 1:
        for i in idx[1:3]:
            print('   other:', repr(o[max(0,i-90):i+40]))
