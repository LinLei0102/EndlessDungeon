import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('adventure-slot-')
print('SLOT:', repr(j[max(0,i-220):i+120]))
k = j.find('actionType+actionDesc')
print('ACTION:', repr(j[max(0,k-420):k+120]))
