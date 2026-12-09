import json, re, collections, html.parser

# ---------- HTML ----------
class P(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.texts = []; self.attrs = []; self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script','style'): self.skip += 1
        for k, v in attrs:
            if k in ('title','placeholder','alt','aria-label','value') and v: self.attrs.append((tag,k,v))
    def handle_endtag(self, tag):
        if tag in ('script','style') and self.skip: self.skip -= 1
    def handle_data(self, d):
        if self.skip: return
        t = d.replace(chr(10),' ').strip()
        if t: self.texts.append(t)
h = open('repo/index.html', encoding='utf-8').read()
p = P(); p.feed(h)
html_texts = collections.Counter(p.texts)
html_attrs = collections.Counter((a[1], a[2]) for a in p.attrs)
print('html text nodes', len(p.texts), 'uniq', len(html_texts))
print('html attrs', len(html_attrs))

# ---------- JS segments ----------
TAG = re.compile(r'<[^>]*>')
CODE_HINTS = ('assets/','http','.svg','.png','.webp','.jpg','.css','.ico','function','=>','px;','.min.js','playfab','PlayFab','crypto','localhost')
def segs_of(s):
    out=[]; pos=0
    for m in TAG.finditer(s):
        if m.start()>pos: out.append(s[pos:m.start()])
        pos=m.end()
    if pos<len(s): out.append(s[pos:])
    return out
def clean(t):
    t = t.strip()
    t = re.sub(r'^["\'>;)]+', '', t)
    t = re.sub(r'[&]nbsp;', ' ', t)
    return t.strip()
def human(t):
    if not re.search('[A-Za-z]', t): return False
    if len(t) < 2: return False
    if re.search(r'[{};]|#[0-9a-fA-F]{3,6}\b', t): return False
    if '  ' in t: t = re.sub(r'\s+',' ',t)
    words = t.split()
    if len(words) == 1:
        w = words[0].strip('.,:!?()')
        if re.match(r'^[a-z][a-z0-9_\-]*$', w): return False          # lowercase identifier
        if re.match(r'^[a-z]+[A-Z]', w): return False                  # camelCase
        if re.search(r'[_\-/]', w): return False
        if len(w) < 2: return False
        return True
    return True
d = json.load(open('work/inv_js.json', encoding='utf-8'))
u = d['uniq']
counts = collections.Counter()
ctxmap = {}
for k, meta in u.items():
    if meta['roles'].get('display',0) == 0: continue
    if any(x in k for x in CODE_HINTS): continue
    for seg in segs_of(k):
        t = clean(seg)
        if human(t):
            counts[t] += meta['n']
            ctxmap.setdefault(t, meta['ctx'][-70:])
print('js segments', len(counts))
allt = collections.Counter()
for t,c in html_texts.items(): allt[t] += c
for t,c in counts.items(): allt[t] += c
def humanhtml(t):
    if not re.search('[A-Za-z]', t): return False
    if re.search(r'^[A-Za-z0-9 _\-.:,+%/]+$', t) and len(t) <= 2: return False
    return True
final = {t:c for t,c in allt.items() if humanhtml(t)}
print('TOTAL unique candidates', len(final))
b = collections.Counter()
for t in final:
    w=len(t.split()); b['one' if w==1 else 'two3' if w<=3 else 'four8' if w<=8 else 'long'] += 1
print(b)
json.dump({'texts': {t: {'n': c} for t,c in final.items()}, 'sql': {t: c for t,c in sql.items()} if False else {}}, open('work/cand.json','w',encoding='utf-8'), ensure_ascii=False)
json.dump({t: c for t,c in final.items()}, open('work/cand2.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
print('sample long:'); [print(repr(x)) for x in sorted([t for t in final if len(t.split())>6], key=len)[:8]]
print('sample one:'); print(json.dumps(sorted([t for t in final if len(t.split())==1])[:60], ensure_ascii=False))