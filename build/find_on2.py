import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
c = open('repo/orig/constant.min.js', encoding='utf-8').read()
print('--- On/Off in game.js ---')
for m in list(re.finditer(r'"On"|\'On\'|"Off"|\'Off\'', j))[:8]:
    print(repr(j[max(0,m.start()-150):m.start()+80]))
print('--- listName ---')
m = re.search(r'listName: \[([^\]]*)\]', c)
names = re.findall(r'"([^"]*)"', m.group(1))
print(len(names))
print(names)
