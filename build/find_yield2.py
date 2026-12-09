import re
for f in ['repo/assets/js/game.min.js','repo/assets/js/constant.min.js','repo/index.html']:
    s = open(f, encoding='utf-8').read()
    for m in list(re.finditer(r'["\'](Yield|yield)[^"\']*["\']', s))[:6]:
        print(f.split('/')[-1], repr(m.group(0)), '|', repr(s[max(0,m.start()-90):m.start()+30]))
