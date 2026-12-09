p = 'repo/index.html'
h = open(p, encoding='utf-8').read()
old = '<div class="d-flex flex-wrap paste-wrap" style="gap:6px;margin-bottom:6px">'
new = '<div class="d-flex flex-wrap paste-wrap align-items-center" style="gap:6px;margin-bottom:6px">'
c = h.count(old)
if c: h = h.replace(old, new)
print('align', c)
old2 = '<div class="d-flex flex-wrap" style="gap:6px;margin-bottom:6px">'
new2 = '<div class="d-flex flex-wrap align-items-center" style="gap:6px;margin-bottom:6px">'
c2 = h.count(old2)
if c2: h = h.replace(old2, new2)
print('align left', c2)
open(p, 'w', encoding='utf-8', newline='').write(h)
