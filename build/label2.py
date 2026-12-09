import re, json
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
m = re.search(r'var __zhLabelMap=(\{.*?\});', s, re.S)
d = json.loads(m.group(1))
for k in ['Bank','Barracks','Cave','Companion','Gallery','Gods','Tavern','Equipment','Pet']:
    print(k, '->', d.get(k))
print('qmark fixed:', s.count('要查看你的"+firstLetterFormat(newFeature,"uppercase")+"？"'))
