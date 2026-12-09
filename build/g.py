import re, sys
pat = sys.argv[1]; files = sys.argv[2:] or ['repo/assets/js/game.min.js']
for f in files:
    s = open(f, encoding='utf-8').read()
    for m in re.finditer(pat, s):
        print('---', f, m.start())
        print(s[max(0,m.start()-350):m.start()+700].replace(chr(10),' '))