import re, sys

HELPERS = ('var __zhStorage={"backpack":"背包","warehouse":"仓库","refrigerator":"储藏室","storage":"仓库"};'
           'var __zhMaterial={"coin":"金币","orbs":"灵珠","orb":"灵珠","soul":"灵魂","token":"代币","gear":"装备部件",'
           '"equipment":"装备","spirit-stone":"灵石","elite-fragment":"精英碎片","blueprint":"图纸","tower-key":"高塔钥匙",'
           '"partner-material":"同伴材料","equipment-material":"装备材料","clover":"四叶草","ticket":"票券","coupon":"优惠券",'
           '"material":"材料","key":"钥匙"};')

LEGACY = ('window.__kidSave=function(){try{saveGame(true,"7");}catch(e){}};'
          'var __zhEnum={"Battling":"战斗中","Resting":"休息中","Training":"训练中","Died":"死亡","all day":"全天","on progress":"进行中"};'
          'function __zhLegacy(o){if(o&&typeof o==="object"&&typeof o.lastCheckInRewardString==="string"){o.lastCheckInRewardString=o.lastCheckInRewardString.replace(/是(\\d+)(st|nd|rd|th)天的奖励为/,"是第$1天获得的");}if(!o||typeof o!=="object")return o;if(Array.isArray(o)){for(var i=0;i<o.length;i++)o[i]=__zhLegacy(o[i]);return o;}for(var k in o){var v=o[k];if(typeof v==="string"&&__zhEnum[v]){o[k]=__zhEnum[v];}else if(v&&typeof v==="object"){__zhLegacy(v);}}return o;}')

IMGFIX = ('var __zhImgMap=%s;' % open('work/imgmap.json', encoding='utf-8').read().replace('\n', '')) + (
    'document.addEventListener("error",function(e){var t=e.target;if(!t||t.tagName!=="IMG")return;'
    'var src=t.getAttribute("src")||"";var m=src.match(/^(assets\\/images\\/)(.+)\\.(svg|png|webp|jpg|gif)$/);'
    'var st=t.getAttribute("data-zhfb");if(st==="ph")return;if(!m)return;var zh=m[2];if(st!=="map"&&__zhImgMap[zh]){t.setAttribute("data-zhfb","map");t.src=m[1]+__zhImgMap[zh]+"."+m[3];return;}t.setAttribute("data-zhfb","ph");t.src="assets/images/material-placeholder.svg";},true);')

REPL = [
  ('p-1">Your \'+storageString+\'为空', 'p-1">你的 \'+(__zhStorage[storageString]||storageString)+\' 为空'),
  ('">Unlock this \'+storageType+\'于关卡', '">解锁该 \'+(__zhStorage[storageType]||storageType)+\'，需到达关卡 '),
  ('firstLetterFormat(towerData.material,"uppercase","-").replace("-"," ")', '(__zhMaterial[towerData.material]||towerData.material)'),
  ('var showEquipmentIcon = function(equipmentName,showColor=true){ return equipmentName.split(" ").join("-").toLowerCase()+".svg"; };', 'var showEquipmentIcon = function(equipmentName,showColor=true){ return ((window.__zhImgMap||{})[equipmentName]||equipmentName).split(" ").join("-").toLowerCase()+".svg"; };'),
]

def main():
    path = 'repo/assets/js/game.min.js'
    s = open(path, encoding='utf-8').read()
    for old, new in REPL:
        c = s.count(old)
        if c:
            s = s.replace(old, new); print('replaced x%d' % c, old[:50])
        else:
            print('MISS', old[:50])
    anchor = 'var startAllTimer;'
    if '__zhStorage=' not in s:
        s = s.replace(anchor, anchor + HELPERS + LEGACY + IMGFIX, 1); print('helpers inserted')
    old_load = 'hero = JSON.parse(decryptData(data[1],data[0]));'
    if old_load in s and '__zhLegacy(JSON.parse' not in s:
        s = s.replace(old_load, 'hero = __zhLegacy(JSON.parse(decryptData(data[1],data[0])));')
        print('legacy migration wired')
    open(path, 'w', encoding='utf-8', newline='').write(s)

main()