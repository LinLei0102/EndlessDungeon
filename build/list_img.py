import re, os, glob
h = open('repo/index.html', encoding='utf-8').read()
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
files = sorted(glob.glob('repo/assets/images/*'))
img = [f for f in files if os.path.splitext(f)[1].lower() in ('.png','.webp','.jpg','.gif')]
print('bitmap count', len(img))
def refs(name):
    base = os.path.basename(name)
    hits = []
    for label, src in (('index.html', h), ('game.min.js', j)):
        for m in re.finditer(re.escape(base), src):
            ctx = src[max(0,m.start()-80):m.start()].replace('\n',' ')
            hits.append(label + ': ' + ctx[-60:])
    return hits
for f in img:
    base = os.path.basename(f)
    if not re.search(r'tutor|new-game|load-game|dungeon|temple|orb|logo|banner', base, re.I): continue
    r = refs(base)
    print('%-34s %8d  refs=%d  %s' % (base, os.path.getsize(f), len(r), (r[0][-70:] if r else '')))
