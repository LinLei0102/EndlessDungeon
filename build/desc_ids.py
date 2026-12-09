import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find("case 'Coin': case '金币':")
print('COIN BODY:', repr(j[i:i+520]))
k = j.find('var showShopAreaDesc')
print('DESC FN:', j[k:k+700])
