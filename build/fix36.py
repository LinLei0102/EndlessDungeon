import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()

# 1) 定义（若缺失）
if 'var __zhBType' not in s:
    defs = (';var __zhBType=function(v){var m={dps:"DPS ",dpc:"DPC ",crit:"暴击",ability:"能力",gain:""};return m[v]||v;};'
            'var __zhBGroup=function(v){var m={damage:"伤害",chance:"几率",coin:"金币收益",speed:"速度"};return m[v]||v;};'
            'var __zhBTarget=function(v){var m={self:"自身",class:"同职业",hero:"英雄",all:"所有同伴"};if(m[v])return m[v];'
            'if(v&&v.indexOf("class")>=0)return v.replace("class","同职业");return v;};')
    anchor = '})(jQuery);'
    i = s.rfind(anchor)
    s = s[:i] + defs + s[i:]
    print('defs inserted')

# 2) i==11 分支
old11 = "if(i==11) benefitDesc = '提升'+benefitPartnerData.type+'伤害提高'+numberFormat(benefitPercentage)+'% '+benefitTarget+' damage';"
new11 = "if(i==11) benefitDesc = '提升 '+__zhBType(benefitPartnerData.type)+'伤害 '+numberFormat(benefitPercentage)+'%，对'+__zhBTarget(benefitTarget);"
c = s.count(old11)
if c:
    s = s.replace(old11, new11)
    print('i11 branch fixed', c)
else:
    print('i11 MISS')

open(p, 'w', encoding='utf-8', newline='').write(s)
