import re, os
BT = chr(96)
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
cases = dict(re.findall(r'case (\d+): urlImage = "assets/images/([^"]+)"', j))
steps = {'1':'菜单/侧栏','2':'个人资料','3':'统计','4':'成就','5':'世界/战斗','6':'英雄','7':'精英','8':'技能','9':'商店','10':'任务','11':'神器','12':'兵营','13':'同伴','14':'孵化笼','15':'神殿','16':'设置','17':'兑换码'}
print('| 步骤 | 面板 | 运行时加载（改这个） | 大小 | 同名 PNG 备存 |')
print('|---|---|---|---|---|')
for k in sorted(cases, key=lambda x: int(x)):
    f = cases[k]
    p = 'repo/assets/images/' + f
    png = f[:-5] + '.png'
    pp = 'repo/assets/images/' + png
    sz = os.path.getsize(p)//1024 if os.path.exists(p) else -1
    hp = ('%s %d KB' % (png, os.path.getsize(pp)//1024)) if os.path.exists(pp) else '无'
    print('| %s | %s | %s%s%s | %d KB | %s |' % (k, steps.get(k,''), BT, 'assets/images/'+f, BT, sz, hp))
print()
for extra in ['new-game.webp','load-game.webp','tutor-house.png']:
    p = 'repo/assets/images/' + extra
    print(extra, (os.path.getsize(p)//1024) if os.path.exists(p) else 'MISSING')