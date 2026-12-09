import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()

pairs = [
  ("Damage&nbsp;: DPC +&nbsp;", "伤害：DPC +&nbsp;"),
  ("Passive&nbsp;: DPC +&nbsp;", "被动：DPC +&nbsp;"),
  ("</span>&nbsp;each'", "</span>&nbsp;每个'"),
  ("暂无可选 '+equipmentType+'用来装备", "暂无可选'+({weapon:'武器',armor:'护甲',accessory:'饰品',helmet:'头盔',ring:'戒指',boots:'靴子',shield:'盾牌'}[equipmentType]||equipmentType)+'用来装备"),
  ("benefitDesc = '提升'+benefitPartnerData.type+' '+benefitPartnerData.group+'向'+benefitTarget+' by '+numberFormat(benefitPercentage)+'%';",
   "benefitDesc = '提升 '+__zhBType(benefitPartnerData.type)+__zhBGroup(benefitPartnerData.group)+'，对'+__zhBTarget(benefitTarget)+' +'+numberFormat(benefitPercentage)+'%';"),
  ('detailDesc = "by "+numberFormat(totalGainCoin)+" coins"', 'detailDesc = "获得 "+numberFormat(totalGainCoin)+" 金币"'),
  ('detailDesc = "by "+numberFormat(totalOrbs)+"灵珠"', 'detailDesc = "获得 "+numberFormat(totalOrbs)+" 灵珠"'),
  ('trainingDesc = "训练进行中"+partnerAbilityData.name+"能力需要"+partnerData.name+" elite"',
   'trainingDesc = "训练进行中："+partnerAbilityData.name+"（"+partnerData.name+"）"'),
  ('showModalNotification("你必须先升级你的 <b>"+reqName+"</b> 用来升级 "+partnerRequirement.unlockReq+"开始训练前"+partnerData.name+" elite")',
   'showModalNotification("你必须先把 <b>"+reqName+"</b> 升到 "+partnerRequirement.unlockReq+" 级，才能开始训练 "+partnerData.name+"。")'),
  ('showModalNotification("使用成功"+unlockItem.name+"用来升级"+unlockArmy.name+" "+statString)',
   'showModalNotification("已使用 "+unlockItem.name+" 升级 "+unlockArmy.name+" "+statString)'),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new)
    print(('x%d ' % c if c else 'MISS ') + old[:50])

helpers = (';var __zhBType=function(v){var m={dps:"DPS ",dpc:"DPC ",crit:"暴击 ",ability:"能力 ",gain:"收益 "};return m[v]||v;};'
           'var __zhBGroup=function(v){var m={damage:"伤害",chance:"几率",coin:"金币",speed:"速度"};return m[v]||v;};'
           'var __zhBTarget=function(v){var m={self:"自身",class:"同职业",hero:"英雄",all:"所有同伴"};if(m[v])return m[v];'
           'if(v&&v.indexOf("class")>=0)return v.replace("class","同职业");return v;};')
if '__zhBType' not in s:
    anchor = '})(jQuery);'
    i = s.rfind(anchor)
    s = s[:i] + helpers + s[i:]
    print('benefit helpers added')

open(p, 'w', encoding='utf-8', newline='').write(s)
