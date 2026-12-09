
import json, re, sys
base = r"D:\自制产物\Endless Dungeon 汉化\work"
chunk = json.load(open(base + r"\chunk_0.json", encoding="utf-8"))
p1 = json.load(open(base + r"\zh\c0_part1.json", encoding="utf-8"))
p2 = json.load(open(base + r"\zh\c0_part2.json", encoding="utf-8"))
tr = p1 + p2
assert len(tr) == len(chunk), (len(tr), len(chunk))
out = {}
dups = []
for e, t in zip(chunk, tr):
    k = e["en"]
    if k in out: dups.append(k)
    if not t.strip():
        print("EMPTY:", repr(k)); sys.exit(1)
    out[k] = t
# whitespace parity
space_bad = []
nl_bad = []
for e, t in zip(chunk, tr):
    en = e["en"]
    if en.count("\\n") != t.count("\\n") and en.count("/n") != t.count("/n"):
        nl_bad.append(en)
allowed = set("DPCDPSHPVIPIDPcUTCSSSLvZykooo")
residue = []
for e, t in zip(chunk, tr):
    # strip allowed abbreviations then check for latin words
    s = t
    for a in ["DPC","DPS","HP","VIP","ID","Pc","UTC","SSS","Lv","Zykooo"]:
        s = s.replace(a, "")
    s2 = re.sub(r"[^A-Za-z]", "", s)
    if len(s2) > 0:
        residue.append((e["en"], t, s2))
json.dump(out, open(base + r"\zh\chunk_0.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("entries:", len(out), "dupkeys:", len(dups))
print("newline_mismatch:", nl_bad)
print("residue count:", len(residue))
for r in residue[:30]: print("  RES", r)
