import re
o = open('repo/orig/constant.min.js', encoding='utf-8').read()
p = open('repo/assets/js/constant.min.js', encoding='utf-8').read()
def block(s):
    i = s.find('masterDwellers')
    j = s.find('};', i)
    return i, j
oi, oj = block(o)
pi, pj = block(p)
orig_block = o[oi:oj]
names_o = re.findall(r'"([^"]*)"', orig_block)
names_p = re.findall(r'"([^"]*)"', p[pi:pj])
print('names', len(names_o), len(names_p))
patched_block = p[pi:pj]
changed = 0
for x, y in zip(names_o, names_p):
    if re.search(r'[\u4e00-\u9fff]', y) and x:
        patched_block = patched_block.replace('"%s"' % y, '"%s"' % x, 1)
        changed += 1
print('restored', changed)
p = p[:pi] + patched_block + p[pj:]
open('repo/assets/js/constant.min.js','w',encoding='utf-8',newline='').write(p)
