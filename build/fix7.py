import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
# 1) 帮助文本片段
frags = [
  ("<b>最高</b> will focus on unlock and upgrade highest elite", "<b>最高</b> 会优先解锁并升级等级最高的精英"),
  ("Higher percentages will give more priority for upgrades rather than lower percentages.", "百分比越高，该项在升级队列中的优先级越高"),
  ("0% indicates that you don't want to upgrade that part.", "0% 表示你不想升级该项。"),
  ("Unlock percentage indicates when it will unlock new elite / skill / labor compared to your existing coins", "解锁百分比表示：与你当前的金币量相比，它在什么时机解锁新的精英 / 技能 / 金币大师"),
  ("will focus on unlock and upgrade", "会优先解锁并升级"),
]
for old, new in frags:
    c = s.count(old)
    if c: s = s.replace(old, new); print('frag x%d' % c, old[:40])
    else: print('frag MISS', old[:40])
open(p, 'w', encoding='utf-8', newline='').write(s)


for old, new in [('>SELL<', '>\u51fa\u552e<')]:
    c = s.count(old)
    if c: s = s.replace(old, new); print('sell x%d' % c)
open(p, 'w', encoding='utf-8', newline='').write(s)

for old, new in [
  ('* \u6b64\u529f\u80fd\u4f1a\u81ea\u52a8\u8fd0\u884c <i>', '* \u5f53\u4f60\u6709\u8db3\u591f\u91d1\u5e01\u65f6\uff0c\u6b64\u529f\u80fd\u4f1a\u81ea\u52a8\u6267\u884c <i>'),
  ('<i>\u89e3\u9501\u4e0e\u5347\u7ea7</i> \u5f53\u4f60\u6709\u8db3\u591f\u91d1\u5e01\u65f6\u3002', '<i>\u89e3\u9501\u4e0e\u5347\u7ea7</i>\u3002'),
  ('*<b>\u6700\u4f18</b> \u4f1a\u6839\u636e', '*<b>\u300c\u6700\u4f18\u300d</b> \u4f1a\u6309'),
  ('*<b>\u6700\u9ad8</b> \u4f1a\u4f18\u5148', '*<b>\u300c\u6700\u9ad8\u300d</b> \u4f1a\u4f18\u5148'),
]:
    c = s.count(old)
    if c: s = s.replace(old, new); print('polish x%d' % c, old[:30])
open(p, 'w', encoding='utf-8', newline='').write(s)