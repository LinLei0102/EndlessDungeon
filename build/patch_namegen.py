import re
p = 'work/namegen2.py'
s = open(p, encoding='utf-8').read()
if 'name_ov_extra' not in s:
    s = s.replace("groups = json.load(open('work/name_groups.json', encoding='utf-8'))",
                  "try:\n    OV.update(json.load(open('work/name_ov_extra.json', encoding='utf-8')))\nexcept Exception:\n    pass\ngroups = json.load(open('work/name_groups.json', encoding='utf-8'))")
    open(p, 'w', encoding='utf-8').write(s)
    print('ov loader added')
