import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for t in ['"Min"','"Sec"','+"Min"','+"Sec"','"Hour"','"Hours"','"Day"','"Days"','"Permanent"']:
    hits = list(re.finditer(re.escape(t), j))
    print(t, len(hits))
    for m in hits[:2]:
        print('    ', repr(j[max(0,m.start()-100):m.start()+50]))
