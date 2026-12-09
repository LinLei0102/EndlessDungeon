import json, re, collections
units = json.load(open('work/units.json', encoding='utf-8'))
bad_pat = [r'="', r'=\'', r'^[<]', r'\bclass=', r'\bid=', r'\bsrc=', r'\bvalue=', r'\bhref=', r'\bstyle=', r'\bdata-', r'^[\W_]+$', r'^\w+\.\w+$']
def ok(t):
    for p in bad_pat:
        if re.search(p, t): return False
    if not re.search(r'[A-Za-z]{2}', t): return False
    # must contain a real word of 2+ letters
    if not re.search(r'[A-Za-z]{2,}', t): return False
    return True
u2 = {t:c for t,c in units.items() if ok(t)}
print('after filter', len(u2))
json.dump(u2, open('work/units.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
b = collections.Counter()
for t in u2:
    w=len(t.split()); b['one' if w==1 else 'two3' if w<=3 else 'four8' if w<=8 else 'long'] += 1
print(b)
items = sorted(u2, key=lambda t: t.lower())
print(json.dumps(items[:70], ensure_ascii=False))
print('--- ones ---')
print(json.dumps([t for t in items if len(t.split())==1][:150], ensure_ascii=False))