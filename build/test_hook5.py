p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
old = 'window.__shopState=function(){return JSON.stringify({token:String(hero.token),'
new = 'window.__shopState=function(){return JSON.stringify({token:String(hero.token),dpcP:String(hero.bonusShopDpcPercentage),dpsP:String(hero.bonusShopDpsPercentage),mat:hero.material?hero.material.length:-1,'
c = s.count(old)
s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('patched', c)
