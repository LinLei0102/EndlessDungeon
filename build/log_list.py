import re
j = open('repo/assets/js/game.min.js', encoding='utf-8').read()
seen = set()
for m in re.finditer(r'dungeonBattleLog\s*(?:\+?=)\s*(.{0,200}?);', j, re.S):
    seg = m.group(1)
    if seg in seen: continue
    seen.add(seg)
    txt = re.findall(r"'([^']*)'|\"([^\"]*)\"", seg)
    flat = ''.join(a or b for a, b in txt)
    print(repr(flat[:110]))
