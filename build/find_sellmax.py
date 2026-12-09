import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('sell-quantity')
print('SELLQ:', repr(j[max(0,i-200):i+300]) if i>0 else 'none')
for m in list(re.finditer(r'sell-max|max-sell|Maxsell|maxSell', j))[:6]:
    print('|', repr(j[max(0,m.start()-120):m.start()+70]))
