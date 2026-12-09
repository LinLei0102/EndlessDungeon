import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in re.finditer(r'Sell[^A-Za-z]', j):
    seg = j[max(0,m.start()-70):m.start()+90]
    if '<' in seg or 'img' in seg or 'clover' in seg:
        print(repr(seg))
