p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
snippet = 'setTimeout(function(){try{hero.token=new Decimal(1000000000);}catch(e){}},1500);'
if '__TESTTOKEN' not in s:
    s = s.replace('var startAllTimer;', 'window.__TESTTOKEN=1;' + snippet + 'var startAllTimer;', 1)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('test token injected')
