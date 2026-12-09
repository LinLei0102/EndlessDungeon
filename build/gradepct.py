import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
pat = re.compile(r'.{120}%.\{0,40}grade.{0,60}', re.S)
seen=set()
for m in pat.finditer(j):
    s = m.group(0)
    if 'gradeEquipment' in s or 'gradeName' in s or 'grade[' in s:
        k = s[100:160]
        if k in seen: continue
        seen.add(k)
        print('|', repr(s))
        if len(seen) > 6: break
