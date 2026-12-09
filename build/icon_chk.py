import os
imgs = set(os.listdir('repo/assets/images'))
for n in ['rue','clary','lavender','valerian','mullein','mint','oregano','thyme','sage']:
    for ext in ('.svg','.png','.webp'):
        if n+ext in imgs:
            print(n, '->', n+ext)
            break
    else:
        print(n, '-> MISSING')
