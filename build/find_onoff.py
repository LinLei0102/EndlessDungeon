import re
h = open('repo/index.html', encoding='utf-8').read()
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
print('--- index.html automation radios ---')
for m in list(re.finditer(r'skill-automation|automation.*radio|name="setting-automation', h))[:3]:
    print(repr(h[max(0,m.start()-120):m.start()+260]))
print('--- Off/On labels in html ---')
for m in list(re.finditer(r'>Off<|>On<|>Off | >On ', h))[:6]:
    print(repr(h[max(0,m.start()-100):m.start()+30]))
print('--- Phobos ---')
for name, s in (('game', j), ('const', c), ('html', h)):
    for m in list(re.finditer('Phobos', s))[:2]:
        print(name, repr(s[max(0,m.start()-160):m.start()+120]))
