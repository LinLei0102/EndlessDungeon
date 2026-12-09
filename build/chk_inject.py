import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = s.find('__zhFixSrc')
print(s[max(0,i-40):i+700])
