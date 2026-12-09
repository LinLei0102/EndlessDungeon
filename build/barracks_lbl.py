import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in ['Spirit Stone', 'Elite Fragment', 'Base DPS', 'Ability Damage', 'Crit Chance', 'Crit Damage', 'Enhance Elite', 'Type :', 'Status :']:
    hits = [m.start() for m in re.finditer(re.escape(pat), j)]
    print('==', pat, len(hits))
    for i in hits[:2]:
        print('   ', repr(j[max(0,i-90):i+70]))
