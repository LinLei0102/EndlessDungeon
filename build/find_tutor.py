import re
for f in ['repo/orig/game.min.js','repo/orig/index.html','repo/orig/constant.min.js','repo/assets/js/aSimpleTour.js']:
    s = open(f, encoding='utf-8').read()
    for m in list(re.finditer('This is your world', s))[:2]:
        print(f, '|', repr(s[max(0,m.start()-300):m.start()+500]))
