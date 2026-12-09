import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
BS = chr(92)
NL = BS + 'n'
old = ('* The total tower damage is the sum of level 1 DPS of every unlocked battling elite plus the DPC from the fortress ' + NL
       + ' * Tower keys will reset daily at midnight (00.00am) ' + NL
       + ' * You can grind previously cleared tower floors repeatedly ' + NL
       + ' * You can buy extra tower keys with tokens (click on the <b>+</b> 号，就在可用钥匙按钮旁边）')
new = ('* 高塔总伤害 = 每只已解锁出战精英的 1 级 DPS 之和，再加上堡垒提供的 DPC ' + NL
       + ' * 高塔钥匙每天午夜（00:00）重置 ' + NL
       + ' * 你可以反复刷已通关的高塔层数 ' + NL
       + ' * 可以用代币购买额外的高塔钥匙（点击可用钥匙按钮旁边的 <b>+</b>）')
c = s.count(old)
print('found', c)
if c: s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)

old2 = ('"<b>1st warning</b> we detected that you are using auto clicker tools.' + NL + ' 你的 <b>leaderboard score will reset to 0</b> if you got 第二次警告"')
new2 = ('"<b>第 1 次警告</b> 我们检测到你正在使用自动点击工具。' + NL + ' 如果收到第 2 次警告，你的 <b>排行榜分数将被清零</b>"')
c2 = s.count(old2)
print('ac found', c2)
if c2: s = s.replace(old2, new2)
open(p, 'w', encoding='utf-8', newline='').write(s)