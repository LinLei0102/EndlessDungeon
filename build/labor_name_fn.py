import re
o = open('repo/orig/game.min.js', encoding='utf-8').read()
i = o.find('var checkLaborName')
print(o[i:i+600])
