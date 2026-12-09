import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for pat in [r'-ticket\.svg', r'type\.toLowerCase\(\)\+"\.svg"|type\.toLowerCase\(\) \+ \x27\.svg\x27']:
    for m in list(re.finditer(pat, j))[:4]:
        print('|', repr(j[max(0,m.start()-150):m.start()+60]))
print('--- imgmap has 近战/隐秘? ---')
import json
m = json.load(open('work/imgmap.json', encoding='utf-8'))
for k in ['近战','远程','隐秘','魔法','枪械','符文','剑','自动点击器','亿万富翁']:
    print(k, '->', m.get(k))
