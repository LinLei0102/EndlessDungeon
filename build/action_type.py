import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'actionType\s*=\s*[^;]{0,80}', j))[:6]:
    print('|', repr(m.group(0)[:90]))
for m in list(re.finditer(r'actionDesc\s*=\s*[^;]{0,60}', j))[:6]:
    print('D|', repr(m.group(0)[:70]))
