import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in [r'" to "', r'army\.', r'的等级', r'存档将被你的']:
    n = len(re.findall(pat, s))
    print(pat, n)
    for m in list(re.finditer(pat, s))[:2]:
        print('   ', repr(s[max(0,m.start()-70):m.start()+50]))
