import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'"的 "\+', j))[:6]:
    print('|', repr(j[max(0,m.start()-200):m.start()+140]))
print('---')
for m in list(re.finditer(r'的 \'\+', j))[:4]:
    print('2|', repr(j[max(0,m.start()-160):m.start()+120]))
