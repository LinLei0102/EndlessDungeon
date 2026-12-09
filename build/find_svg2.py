import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
pats = [r"toLowerCase\(\)\s*\+\s*'\.svg'", r"toLowerCase\(\)\s*\+\s*\"\.svg\"", r"-ticket\.svg", r"toLowerCase\(\)\+\x27-ticket"]
for p in pats:
    hits = re.findall(p, j)
    print(p, len(hits))
for m in list(re.finditer(r"toLowerCase\(\)\s*\+\s*'\.svg'", j))[:6]:
    print('A|', repr(j[max(0,m.start()-120):m.start()+40]))
for m in list(re.finditer(r"-ticket", j))[:8]:
    print('B|', repr(j[max(0,m.start()-120):m.start()+40]))
