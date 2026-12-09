import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for w in ['Training','Died','Battling','Resting','On Quest']:
    print(w, j.count('"%s"' % w) + j.count("'%s'" % w))
print('--- 训练 cmp ---')
for m in list(re.finditer(r'status\s*===\s*"训练"', j))[:3]:
    print(' ', repr(j[max(0,m.start()-80):m.start()+40]))
print('--- assign Training ---')
for m in list(re.finditer(r'status\s*=\s*["\']Training["\']', j))[:3]:
    print(' ', repr(j[max(0,m.start()-80):m.start()+40]))
