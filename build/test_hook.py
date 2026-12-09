p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
hook = 'window.__grantTokens=function(){try{hero.token=new Decimal(1000000000);}catch(e){}};'
if '__grantTokens' not in s:
    s = s.replace('window.__TESTTOKEN=1;', 'window.__TESTTOKEN=1;' + hook, 1)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('hook added')
