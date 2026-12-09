import re
pairs = [
  ('&nbsp;Lv&nbsp;', '&nbsp;等级 '),
  ('Lv&nbsp;<span', '等级 <span'),
  (' Lv<span', ' 等级 <span'),
  ('>Lv <span', '>等级 <span'),
  ("' Lv <span", "' 等级 <span"),
  ('Lv 提升 x', '提升 x 级'),
]
for p, names in (('repo/index.html', 'html'), ('repo/assets/js/game.min.js', 'js'), ('repo/assets/js/constant.min.js', 'const')):
    s = open(p, encoding='utf-8').read()
    n = 0
    for old, new in pairs:
        c = s.count(old)
        if c:
            s = s.replace(old, new); n += c
            print(names, 'x%d' % c, old)
    open(p, 'w', encoding='utf-8', newline='').write(s)


p2 = 'repo/assets/js/game.min.js'
s2 = open(p2, encoding='utf-8').read()
pairs2 = [
  ('"\u5347\u7ea7 Lv"+(godsLevel+1)', '"\u5347\u7ea7\u81f3 "+(godsLevel+1)+" \u7ea7"'),
  ('"\u5347\u7ea7 Lv"+(unlockGods.level+1)', '"\u5347\u7ea7\u81f3 "+(unlockGods.level+1)+" \u7ea7"'),
  (' (Lv \'', ' (\u7b49\u7ea7 \''),
  ('\u5347\u7ea7 Lv\uff1a', '\u5347\u7ea7\u7b49\u7ea7\uff1a'),
  ("' Lv&nbsp;'", "' \u7b49\u7ea7 '"),
  ("' Lv ' + ", "' \u7b49\u7ea7 ' + "),
]
for old, new in pairs2:
    c = s2.count(old)
    if c: s2 = s2.replace(old, new); print('lv x%d' % c, old[:30])
open(p2, 'w', encoding='utf-8', newline='').write(s2)