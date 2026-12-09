import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
def enclosing(idx):
    seg = j[max(0, idx-4000):idx]
    names = re.findall(r'var (\w+)\s*=\s*function', seg)
    return names[-1] if names else '?'
for m in re.finditer(r'writeDungeonBattleLog\(', j):
    print(enclosing(m.start()), '@', m.start())
print('--- cave/tower log ids ---')
h = open('repo/index.html', encoding='utf-8').read()
print([i for i in re.findall(r'id="([^"]+)"', h) if ('log' in i.lower() or 'battle' in i.lower())])
