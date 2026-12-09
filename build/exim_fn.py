import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('var exportData')
print('EXPORT:', j[i:i+900])
print()
for m in list(re.finditer(r'"export-import"', j))[:6]:
    print('VIS|', repr(j[max(0,m.start()-140):m.start()+80]))
