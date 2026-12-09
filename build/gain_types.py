import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('currentGainCoin')
print('--- collectCoin ---')
k = j.find('var collectCoin')
print(j[k:k+700])
