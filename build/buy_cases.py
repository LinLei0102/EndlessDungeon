import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'case "(Coin|Orbs|All Boost|Ticket|Gods Slot)"', j))[:8]:
    print('|', repr(j[max(0,m.start()-220):m.start()+120]))
