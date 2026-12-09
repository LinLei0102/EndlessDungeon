p = 'repo/index.html'
h = open(p, encoding='utf-8').read()
old = 'style="display:inline-block;margin:0;cursor:pointer;width:auto;flex:0 0 auto;padding:1px 6px;font-family:Calibri,cursive,sans-serif"'
new = 'style="display:inline-flex;align-items:center;justify-content:center;line-height:normal;margin:0;cursor:pointer;width:auto;flex:0 0 auto;padding:1px 6px;font-family:Calibri,cursive,sans-serif"'
c = h.count(old)
if c: h = h.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(h)
print('center applied', c)
