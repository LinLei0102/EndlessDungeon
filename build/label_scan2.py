import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
pats = [r'&nbsp;: ', r'"([A-Z][A-Za-z]{2,12}) ?: "', r'>([A-Z][A-Za-z]{3,12})<']
for p in pats:
    hits = []
    for m in re.finditer(p, s):
        seg = s[max(0,m.start()-50):m.start()+40]
        if 'class=' in seg or 'id=' in seg: continue
        hits.append(seg)
    print(p, len(hits))
    for h in hits[:3]: print('   ', repr(h))
