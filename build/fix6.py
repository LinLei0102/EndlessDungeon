import re, json
p = 'repo/assets/js/game.min.js'
s = open(p, encoding='utf-8').read()


role_map = {
 'Queen Faustina': '\u798f\u65af\u8482\u5a1c\u5973\u738b',
 'King Kuro': '\u5e93\u6d1b\u56fd\u738b',
 'Dowager Faustina': '\u798f\u65af\u8482\u5a1c\u592a\u540e',
 'Herald Gajah-Mada': '\u4f20\u4ee4\u5b98\u30fb\u52a0\u67e5\u9a6c\u8fbe',
 'Treasure Hunter': '\u5bfb\u5b9d\u8005',
 'treasure hunter': '\u5bfb\u5b9d\u8005',
 'narator': '\u65c1\u767d',
 'KingdomName': '\u738b\u56fd\u540d',
}
inject = ('var __zhRoleMap=' + json.dumps(role_map, ensure_ascii=False) + ';'
          'function __zhRole(s){if(typeof s!=="string")return s;'
          'var m=__zhRoleMap[s];if(m)return m;'
          'if(/^King /.test(s))return s.replace(/^King /,"\u56fd\u738b ");'
          'if(/^Queen /.test(s))return s.replace(/^Queen /,"\u5973\u738b ");'
          'return s;}')
anchor = 'var startAllTimer;'
if '__zhRoleMap' not in s:
    s = s.replace(anchor, anchor + inject, 1); print('role map injected')
pairs2 = [
  ('componentAction("queen-name","replaceText",currentStory.role)', 'componentAction("queen-name","replaceText",__zhRole(currentStory.role))'),
  ('componentAction("king-name","replaceText",currentStory.role.replace("#username",hero.userName))', 'componentAction("king-name","replaceText",__zhRole(currentStory.role.replace("#username",hero.userName)))'),
]
for old, new in pairs2:
    c = s.count(old)
    if c: s = s.replace(old, new); print('role site x%d' % c)
    else: print('role site MISS', old[:50])
open(p, 'w', encoding='utf-8', newline='').write(s)

for old, new in [('Yield&nbsp;:&nbsp;', '\u4ea7\u51fa\uff1a')]:
    c = s.count(old)
    if c: s = s.replace(old, new); print('yield label x%d' % c)
open(p, 'w', encoding='utf-8', newline='').write(s)

if '__zhDmgUnit' not in s:
    inject2 = ('var __zhDmgUnit={"click":"\u6b21\u70b9\u51fb","sec":"\u79d2","min":"\u5206\u949f","ms":"\u6beb\u79d2","%":"%","\u79d2":"\u79d2"};')
    s = s.replace('var startAllTimer;', 'var startAllTimer;' + inject2, 1)
    print('dmg unit map injected')
for old, new in [
  ('artifactData.descDamage', '(__zhDmgUnit[artifactData.descDamage]||artifactData.descDamage)'),
  ('artifact[i].descDamage', '(__zhDmgUnit[artifact[i].descDamage]||artifact[i].descDamage)'),
]:
    c = s.count(old)
    if c: s = s.replace(old, new); print('dmg site x%d' % c, old[:32])
open(p, 'w', encoding='utf-8', newline='').write(s)