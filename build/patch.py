import json, re, sys, glob, subprocess, os

TAG = re.compile(r'<[^>]*>')
ATTR = re.compile(r'\b(title|placeholder|alt|aria-label|value)="([^"]*)"')

def norm(s):
    s = s.replace('&nbsp;', ' ').replace('\xa0', ' ')
    return re.sub(r'\s+', ' ', s).strip()

def tokens(path):
    out = subprocess.check_output(['node', 'work/tokens.mjs', path])
    return json.loads(out)

def role(src, s, e):
    before = src[max(0,s-24):s].rstrip()
    after = src[e:e+12].lstrip()
    if before.endswith('['):
        pre = before[:-1].rstrip()
        if pre and (pre[-1].isalnum() or pre[-1] in ')]}$_'):
            return 'index'
        return 'display'
    if after.startswith(':'): return 'objkey'
    if re.search(r'(case|===|!==|==|!=|indexOf|startsWith|endsWith|includes|getElementById|querySelector|classList|addEventListener|hasClass|addClass|removeClass|toggleClass|attr|css)\(?\s*$', before): return 'logic'
    return 'display'

class Tr(object):
    def __init__(self, D):
        self.D = D
        self.DN = {}
        for k, v in D.items():
            nk = norm(k)
            if nk and nk not in self.DN: self.DN[nk] = v
        self.keys = sorted(D, key=len, reverse=True)
    def get(self, core):
        if core in self.D: return self.D[core]
        nk = norm(core)
        if nk in self.DN: return self.DN[nk]
        return None
    def text(self, t):
        core = t.strip(' \t\r\n')
        if not core: return t
        lead = t[:len(t)-len(t.lstrip(' \t\r\n'))]; trail = t[len(t.rstrip(' \t\r\n')):]
        v = self.get(core)
        if v is not None: return lead + v + trail
        # strip markup/quote artifacts at the start, e.g. '">Available Key : '
        m = re.match(r'^([^A-Za-z0-9_]+)', core)
        if m:
            rest = core[m.end():]
            v2 = self.get(rest) if rest else None
            if v2 is not None:
                return lead + core[:m.end()] + v2 + trail
        # suffix fallback only when the cut sits on markup punctuation, never inside an identifier
        for i in range(1, len(core) - 1):
            if core[i-1].isalnum() or core[i-1] in '_-':
                continue
            tail = core[i:]
            v3 = self.get(tail)
            if v3 is not None:
                return lead + core[:i] + v3 + trail
        return t

def escape_body(v, q):
    v = v.replace('\r', '')
    v = v.replace('\n', '\\n')
    v = v.replace(q, '\u300c' if q == '"' else '\u300d')
    return v

def patch_js(path, src, tr, force=None, protect=None):
    force = force or {}
    protect = protect or set()
    toks = tokens(path)
    edits = []; stats = {}
    for t in toks:
        raw = t['raw']; r = role(src, t['start'], t['end'])
        if t['value'] in protect:
            stats['protected'] = stats.get('protected', 0) + 1; continue
        if r != 'display' and not (t['value'] in force):
            stats['skip'] = stats.get('skip',0)+1; continue
        if src[t['start']] != raw[0] or src[t['end']-1] != raw[-1]:
            stats['badrange'] = stats.get('badrange',0)+1; continue
        q = raw[0]
        body = raw[1:-1]
        v = tr.get(body)
        if t['value'] in force:
            v = force[t['value']]
        new = None; kind = None
        if v is not None and v != body:
            new = v; kind = 'exact'
        elif v is None:
            def _attr2(m):
                nv = tr.text(m.group(2))
                return '%s="%s"' % (m.group(1), nv) if nv != m.group(2) else m.group(0)
            work = ATTR.sub(_attr2, body)
            if work != body:
                stats['attr_in_literal'] = stats.get('attr_in_literal', 0) + 1
            segs = []; pos = 0
            for m in TAG.finditer(work):
                segs.append(('txt', work[pos:m.start()])); segs.append(('tag', m.group(0))); pos = m.end()
            segs.append(('txt', work[pos:]))
            rebuilt = []; hit = 0
            for kk, val in segs:
                if kk == 'tag':
                    rebuilt.append(val); continue
                nv = tr.text(val)
                if nv != val: hit += 1
                rebuilt.append(nv)
            if hit or work != body:
                new = ''.join(rebuilt); kind = 'segment' if hit else 'attronly'
        if new is None or new == body: continue
        newbody = escape_body(new, q)
        edits.append((t['start'], t['end'], q + newbody + q))
        stats[kind] = stats.get(kind,0)+1
    kept = []; last = len(src)+1
    for s,e,rep in sorted(edits, key=lambda x:(-x[0], -x[1])):
        if e > last:
            stats['overlap'] = stats.get('overlap',0)+1; continue
        kept.append((s,e,rep)); last = s
    out = src
    for s,e,rep in kept:
        out = out[:s] + rep + out[e:]
    stats['applied'] = len(kept)
    return out, stats

def patch_html(src, tr):
    stats = {}
    blocks = []
    def stash(m):
        blocks.append(m.group(0)); return '\x00%d\x00' % (len(blocks)-1)
    tmp = re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>', stash, src)
    def repl_text(m):
        t = m.group(1)
        nv = tr.text(t)
        if nv != t: stats['text'] = stats.get('text',0)+1
        return '>' + nv + '<'
    tmp = re.sub(r'>([^<>]+)<', repl_text, tmp)
    def repl_attr(m):
        k, v = m.group(1), m.group(2)
        nv = tr.text(v)
        if nv != v: stats['attr'] = stats.get('attr',0)+1
        return '%s="%s"' % (k, nv)
    tmp = ATTR.sub(repl_attr, tmp)
    tmp = re.sub('\x00([0-9]+)\x00', lambda m: blocks[int(m.group(1))], tmp)
    return tmp, stats

def main():
    parts = sys.argv[1:]
    dry = '--dry' in parts
    parts = [p for p in parts if p != '--dry']
    D = {}
    for pat in parts:
        for f in sorted(glob.glob(pat)):
            data = json.load(open(f, encoding='utf-8'))
            if isinstance(data, dict): D.update(data)
    print('dict size', len(D))
    tr = Tr(D)
    force = {}
    import os as _os
    if _os.path.exists('work/force.json'):
        for k in json.load(open('work/force.json', encoding='utf-8')):
            if k in D: force[k] = D[k]
    print('force entries', len(force))
    PROTECT = set()
    if _os.path.exists('work/protect.json'):
        PROTECT = set(json.load(open('work/protect.json', encoding='utf-8')))
    print('protected', len(PROTECT))
    for path, kind in [('repo/orig/index.html','html'), ('repo/orig/game.min.js','js'), ('repo/orig/constant.min.js','js')]:
        src = open(path, encoding='utf-8').read()
        if kind == 'html':
            out, st = patch_html(src, tr)
        else:
            out, st = patch_js(path, src, tr, force, PROTECT)
        print(path, st, len(src), '->', len(out))
        if not dry:
            dst = {'repo/orig/index.html':'repo/index.html','repo/orig/game.min.js':'repo/assets/js/game.min.js','repo/orig/constant.min.js':'repo/assets/js/constant.min.js'}[path]
            open(dst, 'w', encoding='utf-8', newline='').write(out)

main()
