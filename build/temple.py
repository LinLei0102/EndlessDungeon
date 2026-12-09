import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('All=All 灵魂')
print('CTX:', repr(j[max(0,i-300):i+200]))
print()
for m in list(re.finditer(r'soulEachFragment', j))[:6]:
    print('|', repr(j[max(0,m.start()-140):m.start()+120]))
