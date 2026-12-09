import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('shop-ok-button')
print(repr(j[max(0,i-200):i+1600]))
