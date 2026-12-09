import re
s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('has Labor map:', '"Labor"' in s, '| 金币大师:', '金币大师' in s)
