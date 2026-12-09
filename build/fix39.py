p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
NL = chr(92) + 'n'

old0 = "let notifString = '你收到';"
new0 = "let notifString = '成功兑换 ';"
c0 = s.count(old0)
if c0: s = s.replace(old0, new0)
print('start', c0)

old1 = ('if(listFragment.length > 1) notifString += numberFormat(fragmentCount)+"碎片' + NL + '"; else notifString += numberFormat(fragmentCount)+"碎片' + NL + '";')
new1 = ('notifString += numberFormat(fragmentCount)+" 个众神碎片：' + NL + '";')
c1 = s.count(old1)
if c1: s = s.replace(old1, new1)
print('line1', c1)

old2 = ('for(let i=0;i<listFragment.length;i++){ if(listFragment[i].count > 1) notifString += numberFormat(listFragment[i].count)+"的碎片"; else notifString += numberFormat(listFragment[i].count)+"的碎片"; notifString += listFragment[i].name+"' + NL + '"; }')
new2 = ('for(let i=0;i<listFragment.length;i++){ notifString += listFragment[i].name+" ×"+numberFormat(listFragment[i].count)+"' + NL + '"; }')
c2 = s.count(old2)
if c2: s = s.replace(old2, new2)
print('line2', c2)

open(p, 'w', encoding='utf-8', newline='').write(s)
