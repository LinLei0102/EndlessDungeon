import re
c = open('repo/orig/constant.min.js', encoding='utf-8').read()
roles = sorted(set(re.findall(r'role:\s*"([^"]+)"', c)))
print('roles', roles)
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'currentStory\.role|story-king-name|story-queen-name|king-name|queen-name', j))[:12]:
    print('|', repr(j[max(0,m.start()-90):m.start()+70]))
