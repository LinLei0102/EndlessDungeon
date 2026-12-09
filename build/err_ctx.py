j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for off in (634897, 641199):
    print('===', off)
    print(j[max(0,off-500):off+220])
