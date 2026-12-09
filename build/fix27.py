import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
start = s.find('var importData = function (){')
end = s.find('}; var saveGame = function', start)
print('span', start, end, end-start)
old = s[start:end+2]
new = (
"var importData = function (){ "
"let raw = ($(\"#import-data\").val()||\"\").replace(/^\\uFEFF/,\"\").replace(/\\s+/g,\"\"); "
"let decryptSaveData = \"\"; "
"if(raw){ try { decryptSaveData = JSON.parse(decryptData(raw, setting.keyGame)); }catch (e) { "
"try{ let data = parseData(raw); decryptSaveData = JSON.parse(decryptData(data[1], data[0])); }catch(e2){ decryptSaveData = \"\"; } } } "
"if(decryptSaveData == \"\" || !decryptSaveData){ $(\"#modalNotification\").modal(\"show\"); "
"componentAction (\"notification-text\", \"replaceText\", \"导入数据有误，原存档未被改动\"); $(\"#notification-ok-button\").val(false); return; } "
"stopAllTimer(); "
"let tempHero = JSON.stringify(decryptSaveData); hero = JSON.parse(tempHero); "
"localStorage.setItem(\"hero\", raw); "
"saveGame(true,\"1\"); "
"$(\"#modalNotification\").modal(\"show\"); componentAction (\"notification-text\", \"replaceText\", \"导入数据成功\"); "
"componentAction (\"import-data\", \"clearArea\", \"\"); $(\"#notification-ok-button\").val(true); "
"};"
)
s = s[:start] + new + s[end+2:]
open(p, 'w', encoding='utf-8', newline='').write(s)
print('replaced, new len', len(new))
