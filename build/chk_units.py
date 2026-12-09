import re
for f in ['repo/index.html','repo/assets/js/game.min.js','repo/assets/js/constant.min.js']:
    s = open(f, encoding='utf-8').read()
    for w in ['Pcs','Sec','Min','Hour','Day','Month','Year','Permanent','Piece']:
        n = len(re.findall(r'(?<![A-Za-z])' + w + r'(?![A-Za-z])', s))
        if n: print(f.split('/')[-1], w, n)
