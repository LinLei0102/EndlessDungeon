import re
h = open('repo/index.html', encoding='utf-8').read()
for m in list(re.finditer(r'id="(export-import|save-game)[^"]*"', h))[:4]:
    print('HIT', repr(h[max(0,m.start()-200):m.start()+300]))
print('---- ids with export/import ----')
print([i for i in re.findall(r'id="([^"]+)"', h) if 'export' in i or 'import' in i or 'save' in i][:20])
