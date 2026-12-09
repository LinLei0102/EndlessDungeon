import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ('let enemyText = (totalKillingCount > 1? " Enemies": "\u654c\u4eba");', 'let enemyText = " \u4e2a\u654c\u4eba";'),
  ('let totalRewardCoinText = (totalRewardCoin.greaterThan(1)? " Coins": "\u91d1\u5e01");', 'let totalRewardCoinText = " \u679a\u91d1\u5e01";'),
  ('offlineText += "\u4f60\u5f53\u524d"+notifTitle+"\u5411"+offlineTimeText(offlineTime)+"\\n";', 'offlineText += "\u4f60\u5df2\u79bb\u7ebf "+offlineTimeText(offlineTime)+"\\n";'),
  ('offlineText += "\u6700\u5927"+notifTitle+" reward "+offlineTimeText(totalOfflineTimeLimit)+"\\n";', 'offlineText += "\u79bb\u7ebf\u6536\u76ca\u4e0a\u9650\u4e3a "+offlineTimeText(totalOfflineTimeLimit)+"\\n";'),
  ('offlineText += "\u4f60\u6b63\u5728\u51fb\u6740"+numberFormat(totalKillingCount)+enemyText+"\\n";', 'offlineText += "\u671f\u95f4\u51fb\u6740 "+numberFormat(totalKillingCount)+enemyText+"\\n";'),
  ('offlineText += "\u4f60\u83b7\u5f97\u4e86"+numberFormat(totalRewardCoin)+totalRewardCoinText+"\\n";', 'offlineText += "\u83b7\u5f97 "+numberFormat(totalRewardCoin)+totalRewardCoinText+"\\n";'),
  ('"<b>1st warning</b> we detected that you are using auto clicker tools.\\n Your <b>leaderboard score will reset to 0</b> if you got 2nd warning"', '"<b>\u7b2c 1 \u6b21\u8b66\u544a</b> \u6211\u4eec\u68c0\u6d4b\u5230\u4f60\u5728\u4f7f\u7528\u81ea\u52a8\u70b9\u51fb\u5de5\u5177\u3002\\n \u5982\u679c\u6536\u5230\u7b2c 2 \u6b21\u8b66\u544a\uff0c\u4f60\u7684 <b>\u6392\u884c\u699c\u5206\u6570\u5c06\u88ab\u6e05\u96f6</b>"'),
  ('\u4f60\u7684 <b>\u5c06\u65e0\u6cd5\u53c2\u52a0\u672c\u5468\u6392\u884c\u699c</b> \u5982\u679c\u4f60\u6536\u5230\u7b2c 3 \u6b21\u8b66\u544a', '\u5982\u679c\u6536\u5230\u7b2c 3 \u6b21\u8b66\u544a\uff0c\u4f60\u5c06 <b>\u65e0\u6cd5\u53c2\u52a0\u672c\u5468\u6392\u884c\u699c</b>'),
]
for old, new in pairs:
    c = s.count(old)
    print(('replaced x%d ' % c) + old[:60] if c else ('MISS ' + old[:60]))
    if c: s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
s = open(p, encoding='utf-8').read()
for old, new in [('Available Key : ', '\u53ef\u7528\u94a5\u5319\uff1a'), ('Complete Floor : ', '\u5b8c\u6210\u5c42\u6570\uff1a'), ('Prize :&nbsp;', '\u5956\u54c1\uff1a&nbsp;')]:
    c = s.count(old)
    print(('global replaced x%d ' % c) + old)
    if c: s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
