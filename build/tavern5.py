import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('insertTavernPeople = function')
seg = j[i:i+4000]
for m in re.finditer(r"appendTavernDiv|people\[i\]\.name|\.name\+'|'.*\.name", seg):
    print('|', repr(seg[max(0,m.start()-100):m.start()+90]))
