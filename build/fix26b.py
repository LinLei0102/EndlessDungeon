p = 'repo/index.html'
h = open(p, encoding='utf-8').read()
old = '<li id="export-import" class="nav-item cursor-button d-none">'
new = '<li id="export-import" class="nav-item cursor-button">'
c = h.count(old)
if c: h = h.replace(old, new); print('nav shown', c)
open(p, 'w', encoding='utf-8', newline='').write(h)
