import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
h = open('repo/index.html', encoding='utf-8').read()
for t in ['Min Value','Sell &amp; Upgrade Equipment','Sell & Upgrade Equipment','>Grade<','>Partner<','>Ok<','Ok<']:
    for name, src in (('js', s), ('html', h)):
        for m in list(re.finditer(re.escape(t), src))[:2]:
            print(name, '|', t, '|', repr(src[max(0,m.start()-70):m.start()+50]))
