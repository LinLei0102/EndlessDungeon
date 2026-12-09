j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
i = j.find('if(listFragment.length > 1) notifString')
print(j[i:i+700])
