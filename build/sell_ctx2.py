import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'>SELL<', s))[:2]:
    print(repr(s[max(0,m.start()-180):m.start()+40]))
