import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in [r'warehouse-item', r'item-detail', r'showDetailDialog', r'detail-dialog']:
    hits = [m.start() for m in re.finditer(pat, j)]
    print('==', pat, len(hits))
    for i in hits[:3]:
        print('   ', repr(j[max(0,i-140):i+140]))
