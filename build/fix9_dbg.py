import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()

anchor = '})(jQuery);'
i = s.rfind(anchor)
s = s[:i] + 'window.__dbg={uh:function(){return hero.heroLevel;}, nf:numberFormat, call:function(){updateHeroLevel();}, un:updateUserName, txt:function(){return $("#hero-level").text();}};' + s[i:]
open(p, 'w', encoding='utf-8', newline='').write(s)
print('debug hook injected')