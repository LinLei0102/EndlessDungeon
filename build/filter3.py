import json, re, collections
u = json.load(open('work/units.json', encoding='utf-8'))
def ok(t):
    if re.search(r'="|=\'|^=|^:', t): return False
    if re.search(r'ABCDEFGHIJKLMNOPQRSTUVWXYZ', t): return False
    if re.match(r'^[\W_]+$', t): return False
    if re.search(r'[;{}<>]', t): return False
    if re.search(r'\d+px\b', t): return False
    if t.strip() in ('&nbsp','&nbsp;','&amp;'): return False
    if len(t.strip()) < 2: return False
    return True
f = {t:c for t,c in u.items() if ok(t)}
print('final units', len(f))
json.dump(f, open('work/final_units.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
b = collections.Counter()
for t in f:
    w=len(t.split()); b['one' if w==1 else 'two3' if w<=3 else 'four8' if w<=8 else 'long'] += 1
print(b)
# categorize names: single capitalized word with no space
single = sorted([t for t in f if len(t.split())==1 and re.match(r'^[A-Z][a-z]{2,}$', t)])
print('single capitalized words', len(single))
json.dump(single, open('work/single_words.json','w',encoding='utf-8'), ensure_ascii=False)
other = sorted([t for t in f if t not in set(single)], key=lambda x: x.lower())
print('others', len(other))
json.dump(other, open('work/other_units.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
print(json.dumps(other[:80], ensure_ascii=False))