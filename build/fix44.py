import re, os, json
cp = 'repo/assets/js/constant.min.js'
c = open(cp, encoding='utf-8').read()
m = json.load(open('work/imgmap.json', encoding='utf-8'))
imgs = set(os.listdir('repo/assets/images'))
i = c.find('potion-material')
seg = c[max(0, i-4000): i+4000]
names = sorted(set(re.findall(r'name:"([^"]+)"', seg)))
added = 0
for n in names:
    slug = m.get(n, n.lower().replace(' ', '-'))
    if not any(slug + e in imgs for e in ('.svg', '.png', '.webp')):
        if m.get(n) != 'material-placeholder':
            m[n] = 'material-placeholder'
            added += 1
json.dump(m, open('work/imgmap.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('mapped to placeholder:', added, '| total', len(m))