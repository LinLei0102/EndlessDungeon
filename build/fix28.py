import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()

shim = ('if(typeof CryptoJS==="undefined"){try{'
        'if(typeof module!=="undefined"&&module&&module.exports&&module.exports.AES){window.CryptoJS=module.exports;}'
        'else{document.write("<scr"+"ipt src=\\"assets/js/crypto-js.min.js\\"></scr"+"ipt>");}'
        '}catch(e){}}')
if 'document.write("<scr"' not in s:
    s = shim + s
    print('crypto shim added')

old_enc = 'var encryptData = function(value=""){ if(value != "") return CryptoJS.AES.encrypt(value, keyData).toString(); else return ""; };'
new_enc = ('var encryptData = function(value=""){ if(value == "") return ""; '
           'try{ if(typeof CryptoJS==="undefined"){ window.__zhNoCrypto=1; return ""; } '
           'return CryptoJS.AES.encrypt(value, keyData).toString(); }catch(e){ window.__zhNoCrypto=1; return ""; } };')
if old_enc in s:
    s = s.replace(old_enc, new_enc)
    print('encrypt guarded')

i = s.find('var decryptData = function')
if i > 0:
    end = s.find('};', i)
    old_seg = s[i:end+2]
    if '__zhNoCrypto' not in old_seg:
        new_seg = ('var decryptData = function(value, key){ try{ '
                   'if(typeof CryptoJS==="undefined"){ window.__zhNoCrypto=1; return ""; } '
                   'if(!value) return ""; key = key || ""; if(key == "") key = keyData; '
                   'let data = CryptoJS.AES.decrypt(value, key); return data.toString(CryptoJS.enc.Utf8); '
                   '}catch(e){ return ""; } };')
        s = s[:i] + new_seg + s[end+2:]
        print('decrypt guarded')

old_exp = 'if(isDownload){ let date = new Date(getCurrentTimestamp());'
new_exp = ('if(!exportSaveData){ $("#modalNotification").modal("show"); '
           'componentAction("notification-text","replaceText", (window.__zhNoCrypto?"存档加密库未加载，暂时无法读写存档":"当前没有可导出的存档，请先让游戏自动保存一次")); '
           '$("#notification-ok-button").val(false); return; } '
           'if(isDownload){ let date = new Date(getCurrentTimestamp());')
if old_exp in s:
    s = s.replace(old_exp, new_exp, 1)
    print('export guarded')

notice = ('setTimeout(function(){try{if(typeof CryptoJS==="undefined"){window.__zhNoCrypto=1;}}catch(e){}},2000);'
          'setTimeout(function(){try{if(window.__zhNoCrypto){'
          '$("#modalNotification").modal("show");'
          'componentAction("notification-text","replaceText",'
          '"存档加密库（crypto-js）没有加载成功，游戏无法保存或读取存档。<br/>请确认 assets/js/crypto-js.min.js 存在，并且页面是通过 HTTP 打开的。"'
          ');$("#notification-ok-button").val(false);}}catch(e){}},3000);')
if notice not in s:
    anchor = '})(jQuery);'
    j = s.rfind(anchor)
    s = s[:j] + notice + s[j:]
    print('notice added')

open(p, 'w', encoding='utf-8', newline='').write(s)
