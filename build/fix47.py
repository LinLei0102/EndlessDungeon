p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
old = 'currentReward = percentage+"% 的"+arrayTowerReward.grade[arrayTowerReward.grade.length-1];'
new = 'currentReward = arrayTowerReward.grade[arrayTowerReward.grade.length-1]+" 级（"+percentage+"%）";'
c = s.count(old)
if c:
    s = s.replace(old, new)
    print('tower reward fixed', c)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('left:', s.count('% 的"'))
