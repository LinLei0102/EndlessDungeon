import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in ['Pc', 'All&nbsp;', r'"All', "'All"]:
    hits = [m.start() for m in re.finditer(re.escape(pat) if not pat.startswith('r') else pat, j)]
    print('==', pat, len(hits))
    for i in hits[:4]:
        print('   ', repr(j[max(0,i-120):i+80]))
