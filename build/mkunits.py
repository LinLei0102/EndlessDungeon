import json, re, collections
cand = json.load(open('work/cand2.json', encoding='utf-8'))
h = open('repo/index.html', encoding='utf-8').read()
ids = set(re.findall(r'id="([^"]+)"', h))
def code_like(t):
    if t.startswith('#') or t.startswith('.') or t.startswith('['): return True
    if t in ids: return True
    if re.match(r'^[\w-]+$', t) and '-' in t and t.islower(): return True
    if re.match(r'^(true|false|null|undefined|NaN)$', t): return True
    if len(t) > 200: return True
    return False
units = {t:c for t,c in cand.items() if not code_like(t)}
print('units', len(units))
b = collections.Counter()
for t in units:
    w=len(t.split()); b['one' if w==1 else 'two3' if w<=3 else 'four8' if w<=8 else 'long'] += 1
print(b)
json.dump(units, open('work/units.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
# chunk by cumulative chars, 8 chunks
items = sorted(units, key=lambda t: (-units[t], t))
total = sum(len(t)+8 for t in items)
target = total/8
chunks=[[]]; acc=0
for t in items:
    chunks[-1].append(t); acc += len(t)+8
    if acc >= target and len(chunks)<8: chunks.append([]); acc=0
for i,ch in enumerate(chunks):
    json.dump(ch, open(f'work/chunk_{i}.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
print('chunks', [len(c) for c in chunks], [sum(len(x) for x in c) for c in chunks])
print('EXAMPLE first 40:'); print(json.dumps(chunks[0][:40], ensure_ascii=False))