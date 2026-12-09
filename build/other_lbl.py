import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
words = ['Train','Slot','Speed','Capacity','Unlock','Level','Max','Total','Status','Type','Name','Bonus','Reward','Require']
for w in words:
    hits = [m.start() for m in re.finditer(r'>[^<]{0,20}' + w + r'[^<]{0,20}<', j)]
    vis = []
    for i in hits[:3]:
        seg = j[max(0,i-40):i+60]
        if '<img' not in seg and 'class=' not in seg:
            vis.append(seg)
    if vis:
        print('==', w, len(hits))
        for v in vis[:2]: print('   ', repr(v))
