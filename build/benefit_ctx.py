import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = s.find("benefitDesc = '提升'+benefitPartnerData.type")
print('BRANCH:', repr(s[max(0,i-420):i+120]))
print()
print('defs:', s.count('var __zhBType'), s.count('var __zhBGroup'), s.count('var __zhBTarget'))
k = s.find('var __zhBType')
print('DEF:', repr(s[k:k+420]) if k>0 else 'none')
