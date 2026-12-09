import json
g = json.load(open('work/name_groups.json', encoding='utf-8'))
m = json.load(open('work/name_zh.json', encoding='utf-8'))
for n in g['masterPeopleDialog']:
    if n in m:
        print(n, '->', m[n])
