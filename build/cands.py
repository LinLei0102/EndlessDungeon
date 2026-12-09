import json, re, collections
d = json.load(open('work/inv_js.json', encoding='utf-8'))
u = d['uniq']
TAG = re.compile(r'<[^>]*>')
SKIP = ('assets/', '.svg', '.png', '.webp', '.jpg', '.css', '.ico', 'http', 'col-', 'd-none', 'btn-')
def visible_segments(s):
    out = []
    pos = 0
    for m in TAG.finditer(s):
        if m.start() > pos: out.append(s[pos:m.start()])
        pos = m.end()
    if pos < len(s): out.append(s[pos:])
    return out
def looks_text(t):
    t = t.strip()
    if not re.search('[A-Za-z]', t): return False
    if len(t) < 2: return False
    if re.match(r'^[\w\-.:/#%]+$', t) and ' ' not in t and not re.match(r'^[A-Z][a-z]+$', t): return False
    return True
segs = collections.Counter()
where = collections.defaultdict(set)
for k, meta in u.items():
    if meta['roles'].get('display', 0) == 0: continue
    if any(x in k for x in SKIP): continue
    for seg in visible_segments(k):
        if looks_text(seg):
            segs[seg] += meta['n']
            for f in meta['files']: where[seg].add(f)
print('segments', len(segs))
buckets = collections.Counter()
def b(s):
    w = len(s.split())
    return 'one' if w==1 else 'two3' if w<=3 else 'four8' if w<=8 else 'long'
for s in segs: buckets[b(s)] += 1
print(buckets)
json.dump({s: {'n': segs[s], 'files': sorted(where[s])} for s in segs}, open('work/segments.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
print('--- long samples ---')
for s in sorted([x for x in segs if b(x)=='long'], key=len)[:15]: print(json.dumps(s)[:150])
print('--- one-word samples ---')
ones = sorted([x for x in segs if b(x)=='one'])
print(len(ones)); print(json.dumps(ones[:80], ensure_ascii=False))