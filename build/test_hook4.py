p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
hooks = ('window.__grantTokens=function(){hero.token=new Decimal(1000000000);return "ok";};'
         'window.__runShop=function(id){try{runShop(id);return "ok";}catch(e){return "ERR:"+e.message;}};'
         'window.__shopState=function(){return JSON.stringify({token:String(hero.token),dpcT:String(hero.tempBonusShopDpcTime),coinT:String(hero.tempBonusShopCoinTime),dpsT:String(hero.tempBonusShopDpsTime),coinP:String(hero.bonusShopCoinPercentage),orbsP:String(hero.bonusShopOrbsPercentage),gods:String(hero.activeGodsSlot)});};')
i = s.rfind('})(jQuery);')
s = s[:i] + hooks + s[i:]
open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok', i)
