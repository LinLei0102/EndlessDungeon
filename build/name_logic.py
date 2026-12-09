import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('加比 in constant:', c.count('加比'))
print('加比 in js:', j.count('加比'))
for m in list(re.finditer(r'name === "([^"]+)"|name == "([^"]+)"', j))[:8]:
    print('|', repr(j[max(0,m.start()-90):m.start()+60]))
