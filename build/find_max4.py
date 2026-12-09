import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r"'[^']{0,12}Max[^']{0,12}'|\"[^\"]{0,12}Max[^\"]{0,12}\"", j))[:12]:
    print('|', repr(m.group(0)), '@', repr(j[max(0,m.start()-90):m.start()+30]))
