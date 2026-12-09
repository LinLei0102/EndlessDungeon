import re
s = open('repo/index.html', encoding='utf-8').read()
for m in list(re.finditer(r'(?<![A-Za-z])(On)(?![A-Za-z])', s))[:14]:
    print(repr(s[max(0,m.start()-90):m.start()+40]))
