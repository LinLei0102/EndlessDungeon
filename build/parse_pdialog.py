# -*- coding: utf-8 -*-
import re, json
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
i = c.find('masterPeopleDialog')
j = c.find('];', i)
names = re.findall(r'name:\s*"([^"]+)"', c[i:j])
print('masterPeopleDialog names', len(names), names[:8])
g = json.load(open('work/name_groups.json', encoding='utf-8'))
g['masterPeopleDialog'] = names
json.dump(g, open('work/name_groups.json','w',encoding='utf-8'), ensure_ascii=False)
print('groups', {k: len(v) for k, v in g.items()})
