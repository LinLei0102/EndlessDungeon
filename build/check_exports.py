import re
h = open('repo/index.html', encoding='utf-8').read()
for w in ['exports', 'module.', 'require(', 'define(']:
    hits = [m.start() for m in re.finditer(re.escape(w), h)]
    print(w, len(hits))
    for i in hits[:2]:
        print('   ', repr(h[max(0,i-80):i+60]))
print('head 600:', h[:600].replace('\n',' '))
