import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
keys = [' each', 'Damage :', 'Passive :', 'weapon用来装备', '用来装备', 'Bartender', '强化收益', 'elite', 'by ']
for k in keys:
    hits = [m.start() for m in re.finditer(re.escape(k), j)]
    print('==', k, len(hits))
    for i in hits[:3]:
        print('   ', repr(j[max(0,i-110):i+80]))
