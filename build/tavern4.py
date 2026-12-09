import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('insertTavernPeople = function')
seg = j[i:i+2600]
for m in re.finditer(r'name', seg):
    print('|', repr(seg[max(0,m.start()-90):m.start()+50]))
    break
print('---')
k = seg.find('tavern-people')
print(repr(seg[k-300:k+400]) if k>0 else 'no tavern-people')
