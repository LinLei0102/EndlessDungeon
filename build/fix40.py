p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ('actionMaterialName = "等级"+unlockItem.upgradeLevel+"的等级"+gradeEquipmentData.name+" "+unlockItem.itemType;',
   'actionMaterialName = gradeEquipmentData.name+" "+unlockItem.itemType+"（Lv "+unlockItem.upgradeLevel+"）";'),
  ('actionHeaderText = "你没有足够的"+actionMaterialName+" to "+actionType.toLowerCase()+"装备";',
   'actionHeaderText = "你没有足够的 "+actionMaterialName+" 用于"+actionType+"装备";'),
  ('appendDetailDialogDiv += "，我叫"+armyName+"，将担任你的"+currentArmyType+" army. <br/> 能为您效力，我深感荣幸。 <br/>你可以在兵营菜单的军营里查看我的详情。";',
   'appendDetailDialogDiv += "，我叫"+armyName+"，将担任你的"+currentArmyType+"部队。<br/> 能为您效力，我深感荣幸。<br/>你可以在兵营的军营里查看我的详情。";'),
  ('let appendDiffDataDiv = "确定要使用你的"+type+" 存档吗？ <br/>请记得你的 "+anotherType+"存档将被你的"+type+"存档数据。";',
   'let appendDiffDataDiv = "确定要用你的"+(type=="cloud"?"云端":"本地")+"存档覆盖吗？<br/>当前的"+(anotherType=="cloud"?"云端":"本地")+"存档会被替换。";'),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new)
    print(('x%d ' % c if c else 'MISS ') + old[:56])
open(p, 'w', encoding='utf-8', newline='').write(s)
