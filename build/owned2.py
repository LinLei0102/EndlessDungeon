import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
hits = [m.start() for m in re.finditer(r'owned', j)]
print('count', len(hits))
for i in hits[:12]:
    print('|', repr(j[max(0,i-120):i+60]))
