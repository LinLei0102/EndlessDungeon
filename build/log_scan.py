import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
names = sorted(set(re.findall(r'([A-Za-z_$][\w$]*BattleLog[\w$]*)', j)))
print('vars:', names)
for v in names:
    lits = re.findall(r'' + re.escape(v) + r'\s*(\+=|=)\s*([^;]{0,160})', j)
    print('==', v, len(lits))
    for op, seg in lits[:8]:
        eng = re.findall(r'[A-Za-z]{3,}', re.sub(r'<[^>]*>', ' ', seg))
        print('   ', op, repr(seg[:120]), '|EN:', eng[:5])
