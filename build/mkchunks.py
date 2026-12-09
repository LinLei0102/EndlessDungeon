import json
f = json.load(open('work/final_units.json', encoding='utf-8'))
inv = json.load(open('work/inv_js.json', encoding='utf-8'))['uniq']
def ctx_for(t):
    # find a literal containing t
    for k, meta in inv.items():
        if t in k:
            i = k.find(t)
            return (k[max(0,i-40):i] + '⟪' + t + '⟫' + k[i+len(t):i+len(t)+40])
    return ''
items = sorted(f, key=lambda x: x.lower())
total = sum(len(t) for t in items)
N = 8
target = total / N
chunks = [[]]; acc = 0
for t in items:
    chunks[-1].append(t); acc += len(t)
    if acc >= target and len(chunks) < N: chunks.append([]); acc = 0
for i, ch in enumerate(chunks):
    data = [{'en': t, 'n': f[t], 'ctx': ctx_for(t)} for t in ch]
    json.dump(data, open(f'work/chunk_{i}.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
print([len(c) for c in chunks], [sum(len(t) for t in c) for c in chunks])