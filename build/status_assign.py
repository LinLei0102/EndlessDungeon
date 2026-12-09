import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
print('--- assignments ---')
for m in list(re.finditer(r'\.status\s*=\s*[\'"]([^\'"]+)[\'"]', j))[:12]:
    print(' ', m.group(1), '@', repr(j[max(0,m.start()-60):m.start()+20]))
print('--- enums in save ---')
o = open('repo/orig/game.min.js', encoding='utf-8').read()
print('orig assignments:', sorted(set(re.findall(r'\.status\s*=\s*[\'"]([^\'"]+)[\'"]', o)))[:12])
