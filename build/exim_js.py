import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for key in ['export-data-button', 'download-data-button', 'import-data-button', 'export-data', 'import-data']:
    print('==', key, j.count(key))
    for m in list(re.finditer(re.escape(key), j))[:2]:
        print('   ', repr(j[max(0,m.start()-160):m.start()+240]))
