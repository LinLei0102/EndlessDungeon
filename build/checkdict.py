import json, glob, re
D = {}
for f in sorted(glob.glob('work/zh/chunk_*.json')) + ['work/manual.json']:
    d = json.load(open(f, encoding='utf-8'))
    for k, v in d.items():
        D[k] = v
print('total', len(D))
bad = []
for k, v in D.items():
    if any(c in v for c in '\n\r\t'):
        bad.append(('ctrl', k, v[:40]))
    elif '"' in v or "'" in v:
        bad.append(('quote', k, v[:40]))
    elif '\\' in v:
        bad.append(('backslash', k, v[:40]))
print('problem values', len(bad))
for b in bad[:20]: print(b)
# also check key escape consistency
