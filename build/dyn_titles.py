import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
pats = ['Click to View ', 'Click to Open ', 'Click To ', 'Click to Buy ', 'Buy Key ', 'Click To Enter ', 'Click to move to stage ', 'Click to view detail info of skill ']
seen = set()
for m in re.finditer(r'title="([^"]*)"', j):
    v = m.group(1)
    if "'+" in v and v not in seen:
        seen.add(v)
        print(repr(v)[:120])
