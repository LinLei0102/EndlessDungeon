import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
snippet = ('window.addEventListener("load",function(){setTimeout(function(){try{updateHeroLevel();updateWeaponLevel();updateCompanion();}catch(e){}},900);});'
           'setTimeout(function(){try{updateHeroLevel();updateWeaponLevel();}catch(e){}},2500);')
if 'updateWeaponLevel();updateCompanion();}catch' not in s:
    anchor = '})(jQuery);'
    i = s.rfind(anchor)
    s = s[:i] + snippet + s[i:]
    print('header refresh injected')
open(p, 'w', encoding='utf-8', newline='').write(s)


for old, new in [
  ("H Coin) -&nbsp;", "\u5c0f\u65f6\u91d1\u5e01) -&nbsp;"),
  ("x Prestige) -&nbsp;", "\u500d\u8f6c\u751f) -&nbsp;"),
  (" Coins) -&nbsp;", "\u679a\u91d1\u5e01) -&nbsp;"),
  (" Coin) -&nbsp;", "\u679a\u91d1\u5e01) -&nbsp;"),
]:
    c = s.count(old)
    if c: s = s.replace(old, new); print('shop frag x%d' % c, old[:20])
open(p, 'w', encoding='utf-8', newline='').write(s)

for old, new in [('unit = "key"', 'unit = "\u94a5\u5319"'), ('unit = "item"', 'unit = "\u9053\u5177"')]:
    c = s.count(old)
    if c: s = s.replace(old, new); print('unit x%d' % c, old)
open(p, 'w', encoding='utf-8', newline='').write(s)