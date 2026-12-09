import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('stat-current-gold-earned')
print(repr(j[max(0,i-700):i+400]))
