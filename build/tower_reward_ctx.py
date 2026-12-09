import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('arrayTowerReward.grade[arrayTowerReward.grade.length-1]')
print('A:', repr(j[max(0,i-700):i+400]))
