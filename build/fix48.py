# -*- coding: utf-8 -*-
import re, json

p = 'repo/assets/js/constant.min.js'
c = open(p, encoding='utf-8').read()
m = json.load(open('work/name_zh.json', encoding='utf-8'))

def rep_block(text):
    def sub(mo):
        return '"%s"' % m.get(mo.group(1), mo.group(1))
    return re.sub(r'"([A-Za-z][A-Za-z\' -]*)"', sub, text)

# masterLabor
i = c.find('masterLabor'); j = c.find('];', i)
seg = c[i:j+2]; new = rep_block(seg)
print('labor', sum(1 for a, b in zip(re.findall(r'"([^"]+)"', seg), re.findall(r'"([^"]+)"', new)) if a != b))
c = c[:i] + new + c[j+2:]

# masterDwellers / masterArmy
for key in ('masterDwellers', 'masterArmy'):
    k = c.find(key); end = c.find('};', k)
    seg = c[k:end+2]; new = rep_block(seg)
    print(key, sum(1 for a, b in zip(re.findall(r'"([^"]+)"', seg), re.findall(r'"([^"]+)"', new)) if a != b))
    c = c[:k] + new + c[end+2:]

# masterPeopleDialog（酒馆访客对话）
k = c.find('masterPeopleDialog'); end = c.find('];', k)
seg = c[k:end+2]; new = rep_block(seg)
print('masterPeopleDialog', sum(1 for a, b in zip(re.findall(r'"([^"]+)"', seg), re.findall(r'"([^"]+)"', new)) if a != b))
c = c[:k] + new + c[end+2:]

open(p, 'w', encoding='utf-8', newline='').write(c)
print('done')
