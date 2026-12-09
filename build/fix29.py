p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
old = 'var localSaveGame = function (forceSave,index) {'
new = 'var localSaveGame = function (forceSave,index) { if(window.__zhNoCrypto){ return; }'
c = s.count(old)
if c and new not in s:
    s = s.replace(old, new, 1)
    print('save guarded', c)
else:
    print('no change', c)
open(p, 'w', encoding='utf-8', newline='').write(s)
