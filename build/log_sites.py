import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('--- log concat sites ---')
for m in list(re.finditer(r'dungeonBattleLog (\+=|=) [^;]{0,120}', j))[:14]:
    print('|', repr(m.group(0)[:130]))
