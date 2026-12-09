import re
for f in ['repo/index.html', 'repo/assets/js/game.min.js', 'repo/assets/js/constant.min.js']:
    s = open(f, encoding='utf-8').read()
    hits = [m.start() for m in re.finditer('Gear', s)]
    print(f, len(hits))
    for i in hits[:4]:
        print('   ', repr(s[max(0,i-90):i+50]))
