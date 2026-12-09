import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r"toLowerCase\(\)\s*\+", j))[:20]:
    seg = j[max(0,m.start()-90):m.start()+50]
    if '.svg' in j[m.start():m.start()+40]:
        print('|', repr(seg))
print('--- ticket concat ---')
for m in list(re.finditer(r"\+\s*[\"']-ticket[\"']", j))[:6]:
    print('T|', repr(j[max(0,m.start()-130):m.start()+40]))
