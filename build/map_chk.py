import json
m = json.load(open('work/imgmap.json', encoding='utf-8'))
for k in ['战斗中','休息中','训练中','已阵亡','死亡','远程','近战','隐秘','剑','魔法','枪械','符文','剑 ','大剑']:
    print(repr(k), '->', m.get(k))
print('total', len(m))
