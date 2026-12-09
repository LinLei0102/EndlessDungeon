import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'switch\(shopData\.(typeName|unit|id)\)', j)):
    seg = j[m.start():m.start()+320]
    print('|', repr(seg[:300]))
    print()
