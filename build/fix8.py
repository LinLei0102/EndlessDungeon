import re
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()
exprs = [
  ('partnerData.type', 'partnerData.type'),
  ('artifactData.type', 'artifactData.type'),
  ('artifact[i].type', 'artifact[i].type'),
  ('unlockArmy.currentType', 'unlockArmy.currentType'),
  ('highestUnlockPartner.status', 'highestUnlockPartner.status'),
]
total = 0
for name, var in exprs:
    pat = re.compile(r"(assets/images/'\s*\+\s*)" + re.escape(name) + r"\.toLowerCase\(\)")
    rep = r"\1((window.__zhImgMap||{})[" + var + r"]||" + name + r".toLowerCase())"
    s, n = pat.subn(rep, s)
    total += n
    print(name, n)
pat = re.compile(r"skillData\.name\.replace\(\" \",\"-\"\)\.toLowerCase\(\)")
s, n = pat.subn('((window.__zhImgMap||{})[skillData.name]||skillData.name.replace(" ","-").toLowerCase())', s)
print('ticket', n); total += n
pat = re.compile(r"abilityTypeData\.name\.charAt\(0\)\.toLowerCase\(\)")
s, n = pat.subn('((window.__zhImgMap||{})[abilityTypeData.name]||abilityTypeData.name).charAt(0).toLowerCase()', s)
print('ability', n); total += n
print('total', total)
open(p, 'w', encoding='utf-8', newline='').write(s)


for name, var in exprs:
    pat2 = re.compile(r'(assets/images/"\s*\+\s*)' + re.escape(name) + r'\.toLowerCase\(\)')
    rep2 = r'\1((window.__zhImgMap||{})[' + var + r']||' + name + r'.toLowerCase())'
    s, n = pat2.subn(rep2, s)
    if n: print('dq', name, n)
pat3 = re.compile(r'"assets/images/"\s*\+\s*highestUnlockPartner\.status\.toLowerCase\(\)')
s, n = pat3.subn('"assets/images/"+((window.__zhImgMap||{})[highestUnlockPartner.status]||highestUnlockPartner.status.toLowerCase())', s)
print('dq status', n)
open(p, 'w', encoding='utf-8', newline='').write(s)

pairs3 = [
  ("towerName.toLowerCase().split(' ').join('-')", "((window.__zhImgMap||{})[towerName]||towerName.toLowerCase().split(' ').join('-'))"),
  ('materialData.name.toLowerCase().split(" ").join("-")', '((window.__zhImgMap||{})[materialData.name]||materialData.name.toLowerCase().split(" ").join("-"))'),
  ('partnerData.name.toLowerCase()', '((window.__zhImgMap||{})[partnerData.name]||partnerData.name.toLowerCase())'),
  ('equipmentData.name.toLowerCase().split(" ").join("-")', '((window.__zhImgMap||{})[equipmentData.name]||equipmentData.name.toLowerCase().split(" ").join("-"))'),
  ('unlockItem.name.toLowerCase().split(" ").join("-")', '((window.__zhImgMap||{})[unlockItem.name]||unlockItem.name.toLowerCase().split(" ").join("-"))'),
  ('partnerData.type.toLowerCase()+" "+benefit', 'partnerData.type.toLowerCase()+" "+benefit'),
]
for old, new in pairs3:
    c = s.count(old)
    if c and old != new:
        s = s.replace(old, new); print('img path x%d' % c, old[:44])
open(p, 'w', encoding='utf-8', newline='').write(s)