import re
c = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
for key, span in [('masterGods', 2500), ('masterArmy', 3000), ('masterDwellers', 6000), ('masterPet', 2500), ('masterSkill', 3000)]:
    i = c.find(key)
    if i < 0: continue
    names = re.findall(r'name:\s*"([^"]+)"', c[i:i+span])
    latin = [n for n in names if re.search(r'[A-Za-z]', n)]
    print(key, 'latin', len(latin), latin[:8])
