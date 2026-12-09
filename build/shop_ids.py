import re
h = open('repo/index.html', encoding='utf-8').read()
print('shop ids:', [i for i in re.findall(r'id="([^"]+)"', h) if 'shop' in i][:20])
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for lit in ['"众神槽位"', '"票券"', '"即时金币"', '"即时灵珠"', '"全部增益"', '"金币"', '"灵珠"']:
    print(lit, j.count(lit))
