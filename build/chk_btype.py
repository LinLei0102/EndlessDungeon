import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = s.find('__zhBType')
print(repr(s[max(0,i-60):i+520]))
