import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()


frag = [
  ('title="Click to View \'', 'title="\u70b9\u51fb\u67e5\u770b \''),
  ('title="Click to Open \'', 'title="\u70b9\u51fb\u6253\u5f00 \''),
  ('title="Click To \'', 'title="\u70b9\u51fb \''),
  ('title="Click to Buy \'', 'title="\u70b9\u51fb\u8d2d\u4e70 \''),
  ('title="Click To Enter \'', 'title="\u70b9\u51fb\u8fdb\u5165 \''),
  ('title="Buy Key \'', 'title="\u8d2d\u4e70\u94a5\u5319 \''),
  ('title="Click to move to stage \'', 'title="\u70b9\u51fb\u79fb\u52a8\u5230\u5173\u5361 \''),
  ('title="Click to view detail info of skill \'', 'title="\u70b9\u51fb\u67e5\u770b\u6280\u80fd\u8be6\u60c5 \''),
  ('+\' Info"', '+\' \u4fe1\u606f"'),
  ('+\' Key"', '+\' \u94a5\u5319"'),
  ('+\' Ability"', '+\' \u80fd\u529b"'),
]
for old, new in frag:
    c = s.count(old)
    if c: s = s.replace(old, new); print('frag x%d' % c, old[:44])
    else: print('frag MISS', old[:44])
open(p, 'w', encoding='utf-8', newline='').write(s)

p2 = 'repo/index.html'
h = open(p2, encoding='utf-8').read()
hp = [
  ('\u4f60\u6210\u529f\u8d2d\u4e70\u4e86 <span id="notif-shop-item"></span>. Please check in your <span id="notif-shop-storage"></span>. ',
   '\u4f60\u6210\u529f\u8d2d\u4e70\u4e86 <span id="notif-shop-item"></span>\uff0c\u5df2\u653e\u5165\u4f60\u7684 <span id="notif-shop-storage"></span> \u4e2d\u3002'),
  ('This is your Temple / Gods &amp; Goddess Area', '\u8fd9\u91cc\u662f\u4f60\u7684\u795e\u6bbf / \u4f17\u795e\u4e0e\u5973\u795e\u533a\u57df'),
  ('5. Show gods &amp; goddess area', '5. \u663e\u793a\u4f17\u795e\u4e0e\u5973\u795e\u533a\u57df'),
]
for old, new in hp:
    c = h.count(old)
    if c: h = h.replace(old, new); print('html x%d' % c, old[:40])
    else: print('html MISS', old[:40])
open(p2, 'w', encoding='utf-8', newline='').write(h)