import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'title="Down"', j))[:3]:
    print(repr(j[max(0,m.start()-260):m.start()+120]))
