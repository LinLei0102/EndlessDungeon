import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('var showWarehouseArea')
seg = j[i:i+14000]
for m in re.finditer(r'showModalNotification\(|componentAction \("notification-text"|\.on\([\'"]click[\'"]', seg):
    print('|', repr(seg[max(0,m.start()-120):m.start()+160]))
