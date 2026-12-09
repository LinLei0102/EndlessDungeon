p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()

pairs = [
  ('dropDownList = ["All=All 灵魂"', 'dropDownList = ["全部=全部 灵魂"'),
  ('let unitName = "Pc"; if(qty > 1) unitName = "件";', 'let unitName = "个";'),
  ('let unitName = "Pc"; if(buyQty > 1) unitName = "件";', 'let unitName = "个";'),
  ('">1 Pc</label>', '">1 个</label>'),
  ('1+" Pc"', '1+" 个"'),
  ('var __zhBType=function(v){var m={dps:"DPS ",dpc:"DPC ",crit:"暴击",ability:"能力",gain:""};return m[v]||v;};',
   'var __zhBType=function(v){var m={dps:"DPS ",dpc:"DPC ",crit:"暴击",ability:"能力",gain:""};return Object.prototype.hasOwnProperty.call(m,v)?m[v]:v;};'),
  ('var __zhBGroup=function(v){var m={damage:"伤害",chance:"几率",coin:"金币收益",speed:"速度"};return m[v]||v;};',
   'var __zhBGroup=function(v){var m={damage:"伤害",chance:"几率",coin:"金币收益",speed:"速度"};return Object.prototype.hasOwnProperty.call(m,v)?m[v]:v;};'),
  ('var __zhBTarget=function(v){var m={self:"自身",class:"同职业",hero:"英雄",all:"所有同伴"};if(m[v])return m[v];',
   'var __zhBTarget=function(v){var m={self:"自身",class:"同职业",hero:"英雄",all:"所有同伴"};if(Object.prototype.hasOwnProperty.call(m,v))return m[v];'),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new)
    print(('x%d ' % c if c else 'MISS ') + old[:52])

open(p, 'w', encoding='utf-8', newline='').write(s)
print('Pc left:', s.count('Pc'))
