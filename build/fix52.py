p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
old = 'if($("#hero-orbs-title").text() != "Orbs : ")'
new = 'if($("#hero-orbs-title").text() != "灵珠：")'
n = s.count(old)
if n: s = s.replace(old, new)
print('orbs title', n)
open(p, 'w', encoding='utf-8', newline='').write(s)
