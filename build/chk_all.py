s = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('All 灵魂:', s.count('All 灵魂'), '| 全部 灵魂:', s.count('全部 灵魂'))
print('Pc:', s.count('Pc'), '| 1 个:', s.count('1 个'))
print("case '全部':", s.count("case '全部'"))
