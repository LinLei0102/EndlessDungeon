import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('Pc:', len(re.findall(r'\bPc\b', s)))
for m in list(re.finditer(r'\bPc\b', s))[:6]:
    print('|', repr(s[max(0,m.start()-90):m.start()+40]))
print('All 灵魂:', s.count('All 灵魂'), '| 全部 灵魂:', s.count('全部 灵魂'))
