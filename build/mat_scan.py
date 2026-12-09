import re, os
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = c.find('potion-material')
seg = c[max(0,i-3000):i+3000]
names = re.findall(r'name:"([^"]+)"', seg)
latin = [n for n in names if re.search(r'[A-Za-z]', n)]
print('potion-material latin names:', latin)
imgs = os.listdir('repo/assets/images')
for k in ('mint','basil','thyme','sage','lavender','oregano','rosemary','parsley','flower','plant','grass'):
    hit = [f for f in imgs if k in f.lower()]
    if hit: print(k, hit[:3])
