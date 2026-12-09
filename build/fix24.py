import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ("switch(shopData.unit){ case 'Hour': case 'Hours':",
   "switch(shopData.unit){ case 'Hour': case 'Hours': case '小时':"),
  ("case 'Days': bonusDuration = shopData.duration * 24 * 3600 * 1000; break; }",
   "case 'Days': case '天': bonusDuration = shopData.duration * 24 * 3600 * 1000; break; }"),
  ("case 'Coin': if(bonusDuration == 0){", "case 'Coin': case '金币': if(bonusDuration == 0){"),
  ("case 'Orbs': if(bonusDuration == 0){", "case 'Orbs': case '灵珠': if(bonusDuration == 0){"),
  ('case "Coin": appendShopDiv', 'case "Coin": case "金币": appendShopDiv'),
  ('case "Orbs": appendShopDiv', 'case "Orbs": case "灵珠": appendShopDiv'),
  ("case 'Coin': bonusPermanentShop = new Decimal(hero.shopCoinLevel)",
   "case 'Coin': case '金币': bonusPermanentShop = new Decimal(hero.shopCoinLevel)"),
  ("case 'Orbs': bonusPermanentShop = new Decimal(hero.shopOrbsLevel)",
   "case 'Orbs': case '灵珠': bonusPermanentShop = new Decimal(hero.shopOrbsLevel)"),
  ('shopDescription = "increase "+shopData.bonusValue+\' \'+shopData.typeName+\'向\'+shopData.unit;',
   'shopDescription = "提升 "+shopData.bonusValue+\' \'+shopData.typeName+\'（\'+shopData.unit+\'）\';'),
  ("shopDescription = 'buy '+shopData.bonusValue+' '+shopData.typeName+' of '+shopData.unit;",
   "shopDescription = '购买 '+shopData.bonusValue+' '+shopData.unit;"),
  ('shopDescription = "increase "+shopData.typeName+\' \'+shopData.bonusValue+\'% 用于\'+shopData.duration+\' \'+shopData.unit;',
   'shopDescription = "提升 "+shopData.typeName+\' \'+shopData.bonusValue+\'%，持续 \'+shopData.duration+\' \'+shopData.unit;'),
  ('let string = "increase"+" "+shopData.typeName+\' \'+shopData.bonusValue+\'% 用于\'+shopData.duration+\' \'+shopData.unit;',
   'let string = "提升 "+shopData.typeName+\' \'+shopData.bonusValue+\'%，持续 \'+shopData.duration+\' \'+shopData.unit;'),
  ('string = "get "+shopData.unit;', 'string = "获得 "+shopData.unit;'),
  ('"你成功免费获得了"+numberFormat(totalGainCoin)+" coin."', '"你成功免费获得了 "+numberFormat(totalGainCoin)+" 枚金币。"'),
  ('hero.shopCoinLevel = 1; componentAction("shop-desc-"+shopData.typeName.toLowerCase()', 'hero.shopCoinLevel = 1; componentAction("shop-desc-coin"'),
  ('hero.shopOrbsLevel = 1; componentAction("shop-desc-"+shopData.typeName.toLowerCase()', 'hero.shopOrbsLevel = 1; componentAction("shop-desc-orbs"'),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new)
    print(('x%d ' % c if c else 'MISS ') + old[:46])
open(p, 'w', encoding='utf-8', newline='').write(s)
