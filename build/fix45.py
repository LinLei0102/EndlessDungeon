p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
pairs = [
  ("'恭喜，你获得了装备 '+equipmentName+'在您的'+storageType+'", "'恭喜，你获得了 '+equipmentName+'，已放入'+((window.__zhStorage||{})[storageType]||storageType)+'"),
  ('"你成功免费获得了票券："+materialData.name+". Please check 在您的 "+unlockItem.storageType',
   '"你成功免费获得了票券："+materialData.name+"，已放入"+((window.__zhStorage||{})[unlockItem.storageType]||unlockItem.storageType)'),
  ('"你成功购买了"+shopData.unit+". Please check 在您的 "+unlockItem.storageType',
   '"你成功购买了"+shopData.unit+"，已放入"+((window.__zhStorage||{})[unlockItem.storageType]||unlockItem.storageType)'),
]
for old, new in pairs:
    c = s.count(old)
    if c: s = s.replace(old, new)
    print(('x%d ' % c if c else 'MISS ') + old[:46])
open(p, 'w', encoding='utf-8', newline='').write(s)
import re
print('Please check left:', len(re.findall(r'Please check', s)), '| 在您的:', s.count('在您的'))