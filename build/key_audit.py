import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
pats = [r'switch\(\s*[\w.\[\]]*\.(type|status|unit|typeName|itemType|partnerType|grade|appearance)\s*\)',
        r'\.(type|status|unit|typeName|itemType|partnerType|appearance)\s*===?\s*"([^"]{1,20})"']
seen = set()
for p in pats:
    for m in re.finditer(p, j):
        seg = j[m.start():m.start()+240]
        key = seg[:60]
        if key in seen: continue
        seen.add(key)
        cases = re.findall(r'case\s*[\'"]([^\'"]{1,24})[\'"]', seg)
        comp = re.findall(r'===?\s*"([^"]{1,20})"', seg)
        print('|', seg[:70].replace('\n',' '), '| cases:', cases[:6], '| cmp:', comp[:4])
