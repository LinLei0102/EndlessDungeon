import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('var showEquipmentIcon')
print(j[i:i+700])
print('---- unit display sites ----')
for m in list(re.finditer(r'\.unit', j))[:14]:
    print(repr(j[max(0,m.start()-90):m.start()+60]))
print('---- zh unit occurrences ----')
for t in ['小时','永久']:
    print(t, len(re.findall(t, j)))
