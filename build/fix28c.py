p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
old = 'setTimeout(function(){try{if(window.__zhNoCrypto){'
new = ('setTimeout(function(){try{if(typeof CryptoJS==="undefined"){window.__zhNoCrypto=1;}}catch(e){}},2000);'
       'setTimeout(function(){try{if(window.__zhNoCrypto){')
c = s.count(old)
s = s.replace(old, new, 1)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('patched', c)
