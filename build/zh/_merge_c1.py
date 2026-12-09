# -*- coding: utf-8 -*-
import json, glob, os, io

base = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(base)

with io.open(os.path.join(root, 'chunk_1.json'), encoding='utf-8') as f:
    src = json.load(f)

keys = [e['en'] for e in src]
parts = sorted(glob.glob(os.path.join(base, 'c1_part*.json')))
merged = {}
dup = []
for p in parts:
    with io.open(p, encoding='utf-8') as f:
        d = json.load(f)
    for k, v in d.items():
        if k in merged:
            dup.append(k)
        merged[k] = v

print('parts', [os.path.basename(p) for p in parts])
print('src entries', len(src), 'unique src', len(set(keys)), 'merged', len(merged))
print('dup across parts', len(dup))
missing = [k for k in keys if k not in merged]
extra = [k for k in merged if k not in set(keys)]
print('missing', len(missing), missing[:5])
print('extra', len(extra), extra[:5])
blank = [k for k, v in merged.items() if not str(v).strip()]
print('blank translations', len(blank), blank[:5])

ok = (not missing) and (not extra) and (not dup) and len(merged) == len(src) and not blank
if ok:
    out = {k: merged[k] for k in keys}
    with io.open(os.path.join(base, 'chunk_1.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write('\n')
    with io.open(os.path.join(base, 'chunk_1.json'), encoding='utf-8') as f:
        chk = json.load(f)
    print('WROTE', len(chk), 'keys; recheck equal:', list(chk.keys()) == keys)
else:
    print('VALIDATION FAILED')
