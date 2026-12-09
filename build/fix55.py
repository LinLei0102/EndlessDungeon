p = 'repo/index.html'
h = open(p, encoding='utf-8').read()
old = 'cursor:pointer;width:auto;flex:0 0 auto;padding:1px 6px"'
new = 'cursor:pointer;width:auto;flex:0 0 auto;padding:1px 6px;font-family:Calibri,cursive,sans-serif"'
c = h.count(old)
if c: h = h.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(h)
print('font applied', c)
