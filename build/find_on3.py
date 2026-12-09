import re
for f in ['repo/index.html','repo/assets/js/game.min.js','repo/assets/js/constant.min.js']:
    s = open(f, encoding='utf-8').read()
    print('==', f, 'On:', len(re.findall(r'(?<![A-Za-z])(On|on)(?![A-Za-z])', s)))
    for m in list(re.finditer(r'>(On|Off)<|"(On|Off)"|\'(On|Off)\'', s))[:6]:
        print('   ', repr(s[max(0,m.start()-120):m.start()+40]))
