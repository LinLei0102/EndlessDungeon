import re
h = open('repo/index.html', encoding='utf-8').read()
print('Lv in html:', len(re.findall('Lv', h)))
for m in list(re.finditer('等级', h))[:3]:
    print('KEEP|', repr(h[max(0,m.start()-70):m.start()+40]))
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('Lv in js:', len(re.findall(r'(?<![A-Za-z])Lv', j)))
