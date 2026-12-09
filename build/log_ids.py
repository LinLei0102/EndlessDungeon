import re
h = open('repo/index.html', encoding='utf-8').read()
print([i for i in re.findall(r'id="([^"]+)"', h) if 'log' in i.lower()][:10])
