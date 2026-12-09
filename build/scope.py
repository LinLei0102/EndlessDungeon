import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for key in ['var startAllTimer;', 'var runShop', '(function', '})(jQuery)', '__grantTokens']:
    print(key, [m.start() for m in re.finditer(re.escape(key), s)][:4])
print('len', len(s))
print('head', repr(s[:200]))
