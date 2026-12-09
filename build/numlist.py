import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
pats = [r'\(i\+1\)\+"\. "', r'\(i\+1\)\+"\."', r"\(i\+1\)\+'\. '"]
for p in pats:
    for m in list(re.finditer(p, j))[:4]:
        print(p, '|', repr(j[max(0,m.start()-160):m.start()+180]))
