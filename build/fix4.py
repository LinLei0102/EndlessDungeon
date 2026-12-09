import re, json
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
LABELS = {
 'Coin-package':'金币袋','Orbs-package':'灵珠袋','Gear':'装备部件','Ticket':'票券','Time-buff':'时效增益',
 'Stat-buff':'属性增益','Tower-buff':'高塔增益','Partner-material':'同伴材料','Equipment-material':'装备材料',
 'Key':'钥匙','Token':'代币','Equipment':'装备','Soul':'灵魂','Orbs':'灵珠','Coin':'金币','Coupon':'优惠券',
 'Hours':'小时','Days':'天','Permanent':'永久','Minutes':'分钟','Seconds':'秒','Minutes':'分钟',
 'Battle':'战斗','Battling':'战斗中','Resting':'休息中','Working':'工作中','Training':'训练中','Died':'已阵亡',
 'On progress':'进行中','Progress':'进行中','Complete':'已完成','Locked':'未解锁','Unlock':'解锁',
 'Partner':'伙伴','Ability':'能力','Skill':'技能','Artifact':'神器','Gods':'众神','God':'神祇',
 'Sec':'秒','sec':'秒','Min':'分','min':'分','Hour':'小时','hour':'小时','Day':'天','day':'天','Hourly':'每小时',
 'Labor':'金币大师','World':'世界','Tower':'高塔','Item':'道具','Quest':'任务','Shop':'商店','Offline':'离线',
 'Billionaire':'亿万富翁','Pet':'宠物','Steal':'窃取',
 'Bank':'银行','Barracks':'兵营','Cave':'洞穴','Companion':'同伴','Gallery':'画廊','Gods':'众神','Tavern':'酒馆','Canteen':'食堂','Dungeon':'地牢','Profile':'个人资料',
 'Dpc-coin':'DPC 金币','Dps-coin':'DPS 金币','DPC-coin':'DPC 金币','DPS-coin':'DPS 金币',
 'dpc-coin':'DPC 金币','dps-coin':'DPS 金币',
}
inject = ('var __zhLabelMap=' + json.dumps(LABELS, ensure_ascii=False) + ';'
          'var __flfOrig=firstLetterFormat;'
          'firstLetterFormat=function(){var r=__flfOrig.apply(null,arguments);return (typeof r==="string" && __zhLabelMap[r]) ? __zhLabelMap[r] : r;};')
anchor = '})(jQuery);'
if '__zhLabelMap' not in s:
    i = s.rfind(anchor)
    s = s[:i] + inject + s[i:]
    print('label wrapper injected at', i)
old = 'arrayItemSorting.push("partner=Partner")'
if old in s:
    s = s.replace(old, 'arrayItemSorting.push("partner=伙伴")')
    print('sort label fixed')
open(p, 'w', encoding='utf-8', newline='').write(s)

for old, new in [
  ('">Sell <img src="assets/images/', '">\u51fa\u552e <img src="assets/images/'),
  ('</img>Gear :<span id="total-partner-sphere">', '</img>\u88c5\u5907\u90e8\u4ef6\uff1a<span id="total-partner-sphere">'),
  ('arrayItemSorting.push("partner=\u4f19\u4f34")', 'arrayItemSorting.push("partner=\u4f19\u4f34")'),
]:
    c = s.count(old)
    if c:
        s = s.replace(old, new); print('global x%d' % c, old[:40])
    else:
        print('MISS', old[:40])
open(p, 'w', encoding='utf-8', newline='').write(s)

for old, new in [('Gear :', '\u88c5\u5907\u90e8\u4ef6\uff1a'), ('Gear:', '\u88c5\u5907\u90e8\u4ef6\uff1a')]:
    c = s.count(old)
    if c: s = s.replace(old, new); print('gear x%d' % c)
open(p, 'w', encoding='utf-8', newline='').write(s)

js_pairs = [
  ("let periodString = 'Sec';", "let periodString = '\u79d2';"),
  ('numberFormat(skillPerCoin)+"Sec /"', 'numberFormat(skillPerCoin)+"\u79d2 /"'),
]
for old, new in js_pairs:
    c = s.count(old)
    if c: s = s.replace(old, new); print('js x%d' % c, old[:40])
    else: print('js MISS', old[:40])
open(p, 'w', encoding='utf-8', newline='').write(s)

p2 = 'repo/index.html'
h = open(p2, encoding='utf-8').read()
for old, new in [('</label>Sec ', '</label>\u79d2 '), ('</label>Min ', '</label>\u5206\u949f ')]:
    c = h.count(old)
    if c: h = h.replace(old, new); print('html x%d' % c, old[:30])
open(p2, 'w', encoding='utf-8', newline='').write(h)

p3 = 'repo/assets/js/constant.min.js'
k = open(p3, encoding='utf-8').read()
for old, new in [('"&nbsp;Click/Sec"', '"&nbsp;\u6bcf\u6b21\u70b9\u51fb/\u79d2"')]:
    c = k.count(old)
    if c: k = k.replace(old, new); print('const x%d' % c)
open(p3, 'w', encoding='utf-8', newline='').write(k)