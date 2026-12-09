import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
pats = [r"\+\' damage\'", r'" damage"', r"\+\' damage", r"each'", r'Passive&nbsp;', r'Damage&nbsp;']
for p in pats:
    n = len(re.findall(p, s))
    print(p, n)
    for m in list(re.finditer(p, s))[:2]:
        print('   ', repr(s[max(0,m.start()-80):m.start()+40]))
