import re, json, sys

def scan_strings(src):
    i = 0; n = len(src); out = []
    prev_sig = ''  # last significant non-space char
    while i < n:
        c = src[i]
        if c == '/' and i+1 < n and src[i+1] == '/':
            j = src.find(chr(10), i)
            i = n if j < 0 else j+1; continue
        if c == '/' and i+1 < n and src[i+1] == '*':
            j = src.find('*/', i+2); i = n if j < 0 else j+2; continue
        if c in '"\'':
            q = c; j = i+1; buf = []
            while j < n:
                d = src[j]
                if d == '\\': buf.append(src[j:j+2]); j += 2; continue
                if d == q: break
                buf.append(d); j += 1
            out.append({'start': i, 'end': j+1, 'quote': q, 'raw': ''.join(buf)})
            prev_sig = q; i = j+1; continue
        if c == '/':
            # regex literal heuristic: previous significant char cannot end expression
            if prev_sig in '' or prev_sig in '=(,:[!&|?{};+-*%<>~^' or prev_sig == '':
                j = i+1; ok = True
                while j < n:
                    d = src[j]
                    if d == '\\': j += 2; continue
                    if d == '[':
                        k = src.find(']', j)
                        j = n if k < 0 else k+1; continue
                    if d == '/': break
                    if d == chr(10): ok = False; break
                    j += 1
                i = j+1; prev_sig = '/'; continue
        if not c.isspace(): prev_sig = c
        i += 1
    return out

src = open('repo/assets/js/game.min.js', encoding='utf-8').read()
toks = scan_strings(src)
print('literals', len(toks))
uniq = {}
for t in toks:
    v = t['raw']
    ctx = src[max(0,t['start']-40):t['start']]
    after = src[t['end']:t['end']+6]
    if v not in uniq:
        uniq[v] = {'count': 1, 'ctx': ctx, 'after': after, 'len': len(v)}
    else:
        uniq[v]['count'] += 1
print('unique', len(uniq))
alpha = {k:v for k,v in uniq.items() if re.search('[A-Za-z]', k)}
print('alpha', len(alpha))
disp = {k:v for k,v in alpha.items() if re.search('[A-Za-z]{2}', k) and not re.match(r'^[a-z]+([A-Z][a-z]*)*$', k)}
print('displayish', len(disp))
json.dump({k: {'count': v['count'], 'ctx': v['ctx'], 'after': v['after']} for k,v in uniq.items()}, open('work/lits.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
sample = sorted([k for k in disp if ' ' in k], key=len)[:60]
print(json.dumps(sample, ensure_ascii=False, indent=0)[:3000])