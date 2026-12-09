import re
for f in ['repo/assets/js/game.min.js','repo/assets/js/constant.min.js','repo/index.html']:
    s = open(f, encoding='utf-8').read()
    for pat in [r'Yield\s*:', r'Orbs x', r'[\u4e00-\u9fff]\?']:
        hits = list(re.finditer(pat, s))
        if hits:
            print('==', f.split('/')[-1], pat, len(hits))
            for m in hits[:3]:
                print('   ', repr(s[max(0,m.start()-110):m.start()+70]))
