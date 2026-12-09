p = 'repo/assets/js/game.en.min.js'
try:
    s = open(p, encoding='utf-8').read()
except FileNotFoundError:
    print('no en build'); raise SystemExit
start = s.find('var importData = function (){')
if start < 0:
    print('en import not found'); raise SystemExit
if '原存档未被改动' in s[start:start+1200]:
    print('en already fixed'); raise SystemExit
end = s.find('}; var saveGame = function', start)
new = (
"var importData = function (){ "
"let raw = ($(\"#import-data\").val()||\"\").replace(/^\\uFEFF/,\"\").replace(/\\s+/g,\"\"); "
"let decryptSaveData = \"\"; "
"if(raw){ try { decryptSaveData = JSON.parse(decryptData(raw, setting.keyGame)); }catch (e) { "
"try{ let data = parseData(raw); decryptSaveData = JSON.parse(decryptData(data[1], data[0])); }catch(e2){ decryptSaveData = \"\"; } } } "
"if(decryptSaveData == \"\" || !decryptSaveData){ $(\"#modalNotification\").modal(\"show\"); "
"componentAction (\"notification-text\", \"replaceText\", \"Invalid save data, your current save was kept\"); $(\"#notification-ok-button\").val(false); return; } "
"stopAllTimer(); let tempHero = JSON.stringify(decryptSaveData); hero = JSON.parse(tempHero); "
"localStorage.setItem(\"hero\", raw); saveGame(true,\"1\"); "
"$(\"#modalNotification\").modal(\"show\"); componentAction (\"notification-text\", \"replaceText\", \"Import success\"); "
"componentAction (\"import-data\", \"clearArea\", \"\"); $(\"#notification-ok-button\").val(true); "
"};"
)
s = s[:start] + new + s[end+2:]
open(p, 'w', encoding='utf-8', newline='').write(s)
print('en import fixed')
