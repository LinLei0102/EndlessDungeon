p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
i = s.find('var importData = function')
print(repr(s[max(0,i-160):i+1100]))
