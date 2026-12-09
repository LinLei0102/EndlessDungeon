# -*- coding: utf-8 -*-
import json, os, re, sys
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(os.path.join(base, "chunk_5.json"), encoding="utf-8"))
merged = {}
for k in range(1, 6):
    p = os.path.join(base, "zh", "c5_part%d.json" % k)
    d = json.load(open(p, encoding="utf-8"))
    for kk, vv in d.items():
        if kk in merged:
            print("DUP", repr(kk)); sys.exit(1)
        merged[kk] = vv
keys_in = [e["en"] for e in src]
print("input", len(src), "merged", len(merged))
missing = [k for k in keys_in if k not in merged]
extra = [k for k in merged if k not in set(keys_in)]
print("missing", len(missing), "extra", len(extra))
if missing: print("MISS_SAMPLE", [repr(x) for x in missing[:10]])
if extra: print("EXTRA_SAMPLE", [repr(x) for x in extra[:10]])
# space-preservation check
bad = []
for k, v in merged.items():
    if k.startswith(" ") != v.startswith(" ") or k.endswith(" ") != v.endswith(" "):
        bad.append((k, v))
print("space_mismatch", len(bad))
for b in bad[:20]: print("SP", repr(b[0]), "->", repr(b[1]))
# ascii residue check (non-name latin)
allow = re.compile(r"^(?:[A-Za-z][A-Za-z .'\-]*)$")
resid = []
for k, v in merged.items():
    if re.search(r"[A-Za-z]{2,}", v):
        resid.append((k, v))
print("latin_residue", len(resid))
for r in resid: print("RES", repr(r[0]), "->", repr(r[1]))
out = os.path.join(base, "zh", "chunk_5.json")
json.dump(merged, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("written", out, len(merged))
