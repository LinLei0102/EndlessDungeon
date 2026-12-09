import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'each', j))[:7]:
    print('EACH|', repr(j[max(0,m.start()-100):m.start()+50]))
print()
for m in list(re.finditer(r'Passive', j))[:2]:
    print('PASS|', repr(j[max(0,m.start()-140):m.start()+80]))
print()
for m in list(re.finditer(r'Bartender', c))[:2]:
    print('BART|', repr(c[max(0,m.start()-100):m.start()+80]))
print()
for m in list(re.finditer(r'开始训练|训练进行中', j))[:4]:
    print('TRAIN|', repr(j[max(0,m.start()-160):m.start()+120]))
