import re, json, html.parser, collections

def scan_strings(src):
    i = 0; n = len(src); out = []
    prev = ''
    while i < n:
        c = src[i]
        if c == '/' and i+1 < n and src[i+1] == '/':
            j = src.find(chr(10), i); i = n if j < 0 else j+1; continue
        if c == '/' and i+1 < n and src[i+1] == '*':
            j = src.find('*/', i+2); i = n if j < 0 else j+2; continue
        if c in '"\'':
            q = c; j = i+1; buf = []
            while j < n:
                d = src[j]
                if d == '\\': buf.append(src[j:j+2]); j += 2; continue
                if d == q: break
                buf.append(d); j += 1
            out.append({'start': i, 'end': j+1, 'raw': ''.join(buf)})
            prev = q; i = j+1; continue
        if c == '/':
            if prev in '=(,:[!&|?{};+-*%<>~^' or prev == '':
                j = i+1
                while j < n:
                    d = src[j]
                    if d == '\\': j += 2; continue
                    if d == '[':
                        k = src.find(']', j); j = n if k < 0 else k+1; continue
                    if d == '/': break
                    if d == chr(10): break
                    j += 1
                i = j+1; prev = '/'; continue
        if not c.isspace(): prev = c
        i += 1
    return out

def role(src, s, e):
    before = src[max(0,s-24):s]
    after = src[e:e+12]
    bs = before.rstrip(); as_ = after.lstrip()
    if bs.endswith('[') or bs.endswith('(') and False:
        return 'index'
    if as_.startswith(':') and not as_.startswith('::'):
        return 'objkey'
    if re.search(r'(case|===|!==|==|!=|indexOf|startsWith|endsWith|includes|getElementById|querySelector|classList|addEventListener|hasClass|addClass|removeClass|toggleClass|attr|css)\(?\s*$', bs):
        return 'logic'
    return 'display'

inv = []
for f in ['repo/assets/js/game.min.js', 'repo/assets/js/constant.min.js']:
    src = open(f, encoding='utf-8').read()
    toks = scan_strings(src)
    for t in toks:
        r = role(src, t['start'], t['end'])
        inv.append({'f': f.split('/')[-1], 's': t['start'], 'e': t['end'], 'v': t['raw'], 'r': r,
                    'ctx': src[max(0,t['start']-60):t['start']],
                    'aft': src[t['end']:t['end']+20]})
print('occ', len(inv))
c = collections.Counter(i['r'] for i in inv); print(c)
uniq = collections.OrderedDict()
for it in inv:
    k = it['v']
    d = uniq.setdefault(k, {'n': 0, 'roles': collections.Counter(), 'ctx': it['ctx'], 'aft': it['aft'], 'files': set()})
    d['n'] += 1; d['roles'][it['r']] += 1; d['files'].add(it['f'])
print('unique', len(uniq))
disp = [k for k,d in uniq.items() if d['roles']['display'] > 0 and re.search('[A-Za-z]', k)]
print('display-unique', len(disp))
json.dump({'inv': inv, 'uniq': {k: {'n': d['n'], 'roles': dict(d['roles']), 'ctx': d['ctx'], 'aft': d['aft'], 'files': sorted(d['files'])} for k,d in uniq.items()}}, open('work/inv_js.json','w',encoding='utf-8'), ensure_ascii=False)
print('written')