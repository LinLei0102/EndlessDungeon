import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('Welcome Back')
print(j[max(0,i-500):i+1200])
