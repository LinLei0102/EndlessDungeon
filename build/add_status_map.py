import json, re
m = json.load(open('work/imgmap.json', encoding='utf-8'))
add = {'战斗中':'battling','休息中':'resting','训练中':'training','已阵亡':'died','死亡':'died','工作中':'working','待机':'idle','全天':'all-day','进行中':'on-progress'}
n = 0
for k, v in add.items():
    if k not in m:
        m[k] = v; n += 1
json.dump(m, open('work/imgmap.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
print('added', n, 'total', len(m))
b = open('work/build.py', encoding='utf-8').read()
print('mkimgmap in build:', 'mkimgmap' in b)
g = open('work/mkimgmap.py', encoding='utf-8').read()
print('SUPP in gen:', 'SUPP' in g)
