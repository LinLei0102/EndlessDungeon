import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for name in ['shopData.typeName', 'shopData.unit']:
    print('==', name, len(re.findall(re.escape(name), j)))
    for m in re.finditer(re.escape(name), j):
        print('   ', repr(j[max(0,m.start()-70):m.start()+50]))
