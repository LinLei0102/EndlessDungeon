import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()

pairs = [
  ("class=\"col-xl-12 col-lg-12 col-md-12 col-sm-12 col-12 m-0 good-info\">'+selectedName+'</div>'",
   "class=\"col-xl-12 col-lg-12 col-md-12 col-sm-12 col-12 m-0 good-info\">'+__zhPeopleName(selectedName)+'</div>'"),
  ('var __zhBType=function(v){var m={dps:"DPS ",dpc:"DPC ",crit:"暴击 ",ability:"能力 ",gain:"收益 "};return m[v]||v;};',
   'var __zhBType=function(v){var m={dps:"DPS ",dpc:"DPC ",crit:"暴击",ability:"能力",gain:""};return m[v]||v;};'),
  ('var __zhBGroup=function(v){var m={damage:"伤害",chance:"几率",coin:"金币",speed:"速度"};return m[v]||v;};',
   'var __zhBGroup=function(v){var m={damage:"伤害",chance:"几率",coin:"金币收益",speed:"速度"};return m[v]||v;};'),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new)
    print(('x%d ' % c if c else 'MISS ') + old[:56])

helper = ';var __zhPeopleName=function(n){var m={Bartender:"酒保"};return m[n]||n;};'
if '__zhPeopleName=' not in s:
    anchor = '})(jQuery);'
    i = s.rfind(anchor)
    s = s[:i] + helper + s[i:]
    print('people name helper added')

open(p, 'w', encoding='utf-8', newline='').write(s)
