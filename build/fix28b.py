p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
snippet = ('setTimeout(function(){try{if(window.__zhNoCrypto){'
           '$("#modalNotification").modal("show");'
           'componentAction("notification-text","replaceText",'
           '"存档加密库（crypto-js）没有加载成功，游戏将无法保存/读取存档。<br/>请确认 assets/js/crypto-js.min.js 存在，且页面是通过 HTTP 打开的。"'
           ');$("#notification-ok-button").val(false);}}catch(e){}},3000);')
if '__zhNoCrypto' in s and '存档加密库（crypto-js）' not in s:
    anchor = '})(jQuery);'
    i = s.rfind(anchor)
    s = s[:i] + snippet + s[i:]
    print('no-crypto notice added')
open(p, 'w', encoding='utf-8', newline='').write(s)
