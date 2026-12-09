import re, os, json
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
m = json.load(open('work/imgmap.json', encoding='utf-8'))
imgs = set(os.listdir('repo/assets/images'))
i = c.find('potion-material')
seg = c[max(0,i-3000):i+3000]
names = re.findall(r'name:"([^"]+)"', seg)
missing = []
for n in set(names):
    slug = m.get(n, n.lower().replace(' ', '-'))
    if not any(slug+e in imgs for e in ('.svg','.png','.webp')):
        missing.append((n, slug))
print('materials', len(set(names)), 'missing icons', len(missing))
for x in missing[:20]: print(' ', x)
