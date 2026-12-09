p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
i = s.find('var initGame = function')
print('initGame at', i)
guard = ('var initGame = function(){ try{ if(typeof CryptoJS==="undefined"){ '
         '$("#modalNotification").modal("show"); '
         'componentAction("notification-text","replaceText",'
         '"存档加密库（crypto-js）没有加载成功，为避免覆盖你的存档，游戏已停止启动。<br/>请确认 assets/js/crypto-js.min.js 存在，并且页面是通过 HTTP 打开的。"'
         '); $("#notification-ok-button").val(false); return; } }catch(e){} return __zhInitGame.apply(null, arguments); };'
         'var __zhInitGame = function')
s = s[:i] + guard + s[i+len('var initGame = function'):]
open(p, 'w', encoding='utf-8', newline='').write(s)
print('init guard installed')
