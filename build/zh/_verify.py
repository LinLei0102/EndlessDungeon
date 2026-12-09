
import json
base = r"D:\自制产物\Endless Dungeon 汉化\work"
chunk = json.load(open(base + r"\chunk_0.json", encoding="utf-8"))
out = json.load(open(base + r"\zh\chunk_0.json", encoding="utf-8"))
en = [e["en"] for e in chunk]
print("input:", len(chunk), "output keys:", len(out))
print("missing:", [k for k in en if k not in out])
print("extra:", [k for k in out if k not in set(en)])
print("all values non-empty zh:", all(v.strip() for v in out.values()))
print("lead/trail space parity:", all((k != k.strip()) == (out[k] != out[k].strip()) for k in out))
print("sample:", list(out.items())[:3])
