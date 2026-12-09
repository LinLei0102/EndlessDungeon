import re
for f in ['repo/index.html','repo/assets/js/game.min.js','repo/assets/js/constant.min.js']:
    s = open(f, encoding='utf-8').read()
    for w in ['Sec','Min','Hour','Permanent']:
        for m in list(re.finditer(r'(?<![A-Za-z])' + w + r'(?![A-Za-z])', s))[:2]:
            print(f.split('/')[-1], w, '|', repr(s[max(0,m.start()-80):m.start()+40]))
