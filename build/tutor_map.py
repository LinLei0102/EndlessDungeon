import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
m = re.findall(r'case (\d+): urlImage = "assets/images/([^"]+)"', j)
print('tutor cases:', m)
i = j.find('switch(tutorNumber)')
print(j[i-400:i+200].replace('\n',' '))
