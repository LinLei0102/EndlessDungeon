import json, re

NAME_MAP = {
  "Bhayangkara": "巴扬卡拉",
  "Westerling": "韦斯特林",
  "Senopati": "塞诺帕蒂",
  "Aztex": "阿兹特克",
  "Persephone": "珀耳塞福涅",
  "Hebe": "赫柏",
  "Tyche": "堤喀",
}

cp = 'repo/assets/js/constant.min.js'
c = open(cp, encoding='utf-8').read()
for en, zh in NAME_MAP.items():
    old = 'name: "%s"' % en
    n = c.count(old)
    if n:
        c = c.replace(old, 'name: "%s"' % zh)
    print(en, '->', zh, n)
open(cp, 'w', encoding='utf-8', newline='').write(c)

# 图标反查：中文名 -> 原英文 slug
m = json.load(open('work/imgmap.json', encoding='utf-8'))
for en, zh in NAME_MAP.items():
    slug = en.lower().replace(' ', '-')
    m.setdefault(zh, slug)
json.dump(m, open('work/imgmap.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('imgmap', len(m))

# 每击杀 N kill
jp = 'repo/assets/js/game.min.js'
s = open(jp, encoding='utf-8').read()
pairs = [
  ("buffString = '增益：每击杀'+numberFormat(mult)+' kill';",
   "buffString = '增益：每击杀 '+numberFormat(mult)+' 个';"),
  ("passiveString = '被动：每击杀 1 个可获得 1 个代币'+numberFormat(mult)+' kill';",
   "passiveString = '被动：每击杀 1 个可获得 '+numberFormat(mult)+' 个代币';"),
]
for old, new in pairs:
    n = s.count(old)
    if n: s = s.replace(old, new)
    print(('x%d ' % n if n else 'MISS ') + old[:44])
open(jp, 'w', encoding='utf-8', newline='').write(s)
