import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ("+' hours</div>'", "+' 小时</div>'"),
  ('"你上次的奖励是"+ordinalNumber(lastDayCheckInReward)+"天的奖励为"+rewardText', '"你上次的奖励是第"+lastDayCheckInReward+"天获得的"+rewardText'),
]
for old, new in pairs:
    c = s.count(old)
    print(('replaced x%d ' % c) + old[:50] if c else ('MISS ' + old[:50]))
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
