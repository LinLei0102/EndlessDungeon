import re, json, collections
BT = chr(96)
p = 'repo/assets/js/game.min.js'
src = open(p, encoding='utf-8').read()
print('len', len(src))
pat = re.compile('"((?:[^"\\\\]|\\\\.)*)"|' + "'((?:[^'\\\\]|\\\\.)*)'" + '|' + BT + '((?:[^' + BT + '\\\\]|\\\\.)*)' + BT)
lits = [(m.start(), m.group(0)) for m in pat.finditer(src)]
print('literals', len(lits))
uniq = collections.Counter(v for _, v in lits)
print('unique', len(uniq))
alpha = [s for s in uniq if re.search('[A-Za-z]', s)]
space = [s for s in alpha if ' ' in s]
print('alpha', len(alpha), 'withspace', len(space))
longest = sorted(space, key=len)[-25:]
print(json.dumps(longest, ensure_ascii=False)[:2500])