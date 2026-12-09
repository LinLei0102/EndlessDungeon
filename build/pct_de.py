import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'%[^A-Za-z]{0,12}的', j))[:8]:
    print('|', repr(j[max(0,m.start()-150):m.start()+100]))
