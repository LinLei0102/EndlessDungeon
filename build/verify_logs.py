import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('Total DPC:', j.count('Total DPC'), '| 总 DPC:', j.count('总 DPC'))
print('owned label:', j.count('ownedText = "owned"'), '| 已拥有:', j.count('已拥有'))
print('-- writeDungeonBattleLog calls:', len(re.findall(r'writeDungeonBattleLog\(', j)))
for m in list(re.finditer(r'writeDungeonBattleLog\(', j))[:6]:
    print('  ctx:', repr(j[max(0,m.start()-110):m.start()+30]))
