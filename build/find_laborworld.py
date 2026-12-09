import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in ['Labor', 'World']:
    hits = [m.start() for m in re.finditer(pat, j)]
    print('==', pat, len(hits))
    for i in hits[:5]:
        seg = j[max(0,i-120):i+70]
        if '<div' in seg or ':' in seg:
            print('   ', repr(seg))
