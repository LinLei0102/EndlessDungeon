import re, json
o = open('repo/orig/constant.min.js', encoding='utf-8').read()
oj = open('repo/orig/game.min.js', encoding='utf-8').read()
prot = json.load(open('work/protect.json', encoding='utf-8'))
multi = []
for w in prot:
    n = len(re.findall(r'"%s"' % re.escape(w), o)) + len(re.findall(r'"%s"' % re.escape(w), oj))
    if n > 1:
        multi.append((w, n))
print('words used more than once:', len(multi))
for w, n in multi: print(w, n)
