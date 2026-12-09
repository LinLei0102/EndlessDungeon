p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
hook = ('window.__grantTokens=function(){try{hero.token=new Decimal(1000000000);}catch(e){}};'
        'window.__runShop=function(id){try{runShop(id);return "ok";}catch(e){return "ERR:"+e.message;}};'
        'window.__shopState=function(){try{return JSON.stringify({token:String(hero.token),dpcT:String(hero.tempBonusShopDpcTime),coinT:String(hero.tempBonusShopCoinTime),allT:String(hero.tempBonusShopDpsTime),coinP:String(hero.bonusShopCoinPercentage),orbsP:String(hero.bonusShopOrbsPercentage),gods:hero.activeGodsSlot});}catch(e){return "ERR";}};')
if '__runShop' not in s:
    s = s.replace('window.__grantTokens=function(){try{hero.token=new Decimal(1000000000);}catch(e){}};', hook, 1)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('hooks ready')
