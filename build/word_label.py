import json, re, subprocess
toks = json.loads(subprocess.check_output(['node', 'work/tokens.mjs', 'repo/assets/js/game.min.js']))
hits = []
for t in toks:
    v = t['value']
    for m in re.finditer(r'>\s*([A-Z][A-Za-z]{2,12})\s*<', v):
        w = m.group(1)
        if w in ('Span','Div','Img','Br','B','I','Label','Input','Button','Option','Table','Tr','Td'): continue
        hits.append((w, v[:80]))
uniq = sorted(set(hits))
print('ONE-WORD LABELS', len(uniq))
for w, v in uniq[:20]: print(' ', w, '|', repr(v))
