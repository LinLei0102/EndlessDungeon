import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
vals = sorted(set(re.findall(r'newFeature = "([^"]*)"', j)))
print('features:', vals)
h = open('repo/index.html', encoding='utf-8').read()
for m in re.finditer(r'<li[^>]*id="([a-z\-]+)"', h):
    print(m.group(1), end=' ')
print()
