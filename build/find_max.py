import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('--- 为空 templates ---')
for m in list(re.finditer('为空', j))[:10]:
    print('|', repr(j[max(0,m.start()-140):m.start()+40]))
print('--- Max ---')
for m in list(re.finditer(r'Max', j))[:8]:
    print('M|', repr(j[max(0,m.start()-110):m.start()+50]))
