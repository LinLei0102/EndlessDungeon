p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
# 移除之前的注入
import re
s = re.sub(r"window\.__TESTTOKEN=1;window\.__grantTokens=.*?;\n?", "", s, flags=re.S)
s = re.sub(r"window\.__TESTTOKEN=1;", "", s)
hooks = ('window.__TESTTOKEN=1;'
         'window.__grantTokens=function(){try{hero.token=new Decimal(1000000000);}catch(e){}};'
         'window.__runShop=function(id){try{runShop(id);return "ok";}catch(e){return "ERR:"+e.message;}};'
         'window.__shopState=function(){try{return JSON.stringify({token:String(hero.token),dpcT:String(hero.tempBonusShopDpcTime),coinT:String(hero.tempBonusShopCoinTime),dpsT:String(hero.tempBonusShopDpsTime),coinP:String(hero.bonusShopCoinPercentage),orbsP:String(hero.bonusShopOrbsPercentage)});}catch(e){return "ERR:"+e.message;}};')
anchor = '})(jQuery);'
i = s.rfind(anchor)
s = s[:i] + hooks + s[i:]
open(p, 'w', encoding='utf-8', newline='').write(s)
print('hooks at end', i)
