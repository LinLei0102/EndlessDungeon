import re, json
files = ['repo/assets/js/aSimpleTour.js','repo/assets/js/kofi-widget.js','repo/assets/js/scrollTo.js','repo/assets/js/playFab.js']
TAG = re.compile(r'<[^>]*>')
for f in files:
    s = open(f, encoding='utf-8').read()
    lits = re.findall(r'"([^"\\]{4,120})"|\'([^\'\\]{4,120})\'', s)
    words = [ (a or b) for a,b in lits if re.search(r'[A-Za-z]{3,}\s+[A-Za-z]{3,}', a or b) ]
    print('==', f, 'candidate phrases', len(words))
    for w in words[:25]: print('   ', w)
