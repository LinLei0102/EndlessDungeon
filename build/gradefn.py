import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
for m in list(re.finditer(r'var (show\w*Grade\w*|show\w*Enhance\w*|\w*GradeList\w*) = function', j))[:8]:
    print(m.group(1))
print('--- grade in html ---')
h = open('repo/index.html', encoding='utf-8').read()
print([i for i in re.findall(r'id="([^"]+)"', h) if 'grade' in i.lower() or 'enhance' in i.lower()][:12])
