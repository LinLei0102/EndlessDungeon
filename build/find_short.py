import re
h = open('repo/index.html', encoding='utf-8').read()
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for t in ['>Gear<', '>Use<', '>Sell<', '>No<', '"Min"', '"Sec"', 'Sec<', 'Min<', '>Pcs<', 'Pcs"']:
    for label, src in (('html', h), ('js', j)):
        for m in list(re.finditer(re.escape(t), src))[:2]:
            print(label, '|', t, '|', repr(src[max(0,m.start()-90):m.start()+60]))
